from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from models import (
    DetailLevel,
    Dimensions,
    ErrorPayload,
    ErrorResponse,
    ModelDataResponse,
    ModelRequest,
    OutputFormat,
    WebHealthResponse,
    WebModelRequest,
)
from services.element_service import ElementLookupError, PeriodicElementService
from services.model_builder import ModelBuilderService
from services.model_service import BlenderExecutionError, ModelGenerationService
from services.script_service import BlenderScriptService
from services.spec_service import SpecificationService
from utils.file_utils import EXPORTS_DIR, build_request_id, ensure_directories, utc_now_iso


BASE_DIR = Path(__file__).resolve().parent
ensure_directories()

app = FastAPI(
    title="Forge3D Browser Generator",
    description="Web-based 3D model generator that converts structured user input into interactive browser-rendered models.",
    version="1.5.0",
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

scene_builder = ModelBuilderService()
spec_service = SpecificationService()
element_service = PeriodicElementService()
script_service = BlenderScriptService()
blender_service = ModelGenerationService()


def error_response(
    status_code: int, code: str, message: str, details: dict[str, Any] | None = None
) -> JSONResponse:
    payload = ErrorResponse(
        error=ErrorPayload(code=code, message=message, details=details or {})
    )
    return JSONResponse(status_code=status_code, content=payload.model_dump(mode="json"))


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    del request
    return error_response(
        422,
        "validation_error",
        "Request validation failed.",
        {"issues": exc.errors()},
    )


@app.exception_handler(BlenderExecutionError)
async def blender_exception_handler(
    request: Request, exc: BlenderExecutionError
) -> JSONResponse:
    del request
    return error_response(503, "blender_execution_error", exc.message, exc.details)


@app.exception_handler(ElementLookupError)
async def element_lookup_exception_handler(
    request: Request, exc: ElementLookupError
) -> JSONResponse:
    del request
    return error_response(422, "element_lookup_error", exc.message)


@app.get("/", include_in_schema=False)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"title": "Forge3D Browser Generator"},
    )


@app.get("/favicon.ico", include_in_schema=False)
async def favicon() -> Response:
    return Response(status_code=204)


@app.get("/health", response_model=WebHealthResponse, tags=["System"])
async def health() -> WebHealthResponse:
    return WebHealthResponse(
        status="ok",
        blender_available=blender_service.blender_available(),
        timestamp=utc_now_iso(),
    )


@app.post(
    "/generate-model-data",
    response_model=ModelDataResponse,
    responses={422: {"model": ErrorResponse}},
    tags=["Generation"],
)
async def generate_model_data(request: WebModelRequest) -> ModelDataResponse:
    return scene_builder.build_model_data(request)


@app.post(
    "/generate-glb",
    responses={422: {"model": ErrorResponse}, 503: {"model": ErrorResponse}},
    tags=["Generation"],
)
async def generate_glb(request: WebModelRequest) -> JSONResponse:
    blender_request = _to_blender_request(request)
    request_id = build_request_id(request.object_name)
    specification = (
        element_service.generate(blender_request)
        if element_service.supports(blender_request)
        else spec_service.generate(blender_request)
    )
    bundle = script_service.generate(request_id, blender_request, specification)
    blender_service.run(bundle["script_path"], bundle["export_path"])

    file_name = Path(bundle["export_path"]).name
    return JSONResponse(
        content={
            "status": "completed",
            "file_name": file_name,
            "download_url": f"/download/{file_name}",
            "export_path": bundle["export_path"],
        }
    )


@app.get("/download/{file_name}", include_in_schema=False)
async def download_model(file_name: str) -> FileResponse:
    file_path = EXPORTS_DIR / file_name
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Requested model file was not found.")
    return FileResponse(path=str(file_path), filename=file_name, media_type="model/gltf-binary")


def _to_blender_request(request: WebModelRequest) -> ModelRequest:
    shape = "furniture" if request.shape == "custom-basic" else request.shape
    return ModelRequest(
        object_name=request.object_name,
        category=request.category,
        shape=shape,
        dimensions=Dimensions(width=request.width, height=request.height, depth=request.depth),
        material=request.material.value,
        primary_color=request.primary_color,
        secondary_color=request.secondary_color,
        style=request.style.value,
        texture_type=request.texture_type.value,
        features=request.features,
        level_of_detail=DetailLevel(request.level_of_detail.value),
        animation_required=False,
        animation_type=None,
        output_format=OutputFormat.GLB,
        web_optimized=request.web_optimized,
    )
