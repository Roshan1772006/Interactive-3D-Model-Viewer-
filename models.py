from __future__ import annotations

from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


CHAIR_EXAMPLE: dict[str, Any] = {
    "object_name": "Scandi Chair",
    "category": "chair",
    "shape": "furniture",
    "dimensions": {"width": 0.55, "height": 0.95, "depth": 0.6},
    "material": "wood",
    "primary_color": "oak",
    "secondary_color": "white",
    "style": "modern",
    "texture_type": "wood grain",
    "features": ["legs", "backrest"],
    "level_of_detail": "medium",
    "animation_required": False,
    "animation_type": None,
    "output_format": "glb",
    "web_optimized": True,
}

CABINET_EXAMPLE: dict[str, Any] = {
    "object_name": "Micro Cabinet",
    "category": "cabinet",
    "shape": "box",
    "dimensions": {"width": 0.8, "height": 1.1, "depth": 0.45},
    "material": "metal",
    "primary_color": "#8C949A",
    "secondary_color": "#2B2F33",
    "style": "industrial",
    "texture_type": "metallic",
    "features": ["doors", "handles", "shelves"],
    "level_of_detail": "high",
    "animation_required": True,
    "animation_type": "door_swing",
    "output_format": "obj",
    "web_optimized": False,
}

ATOM_EXAMPLE: dict[str, Any] = {
    "object_name": "Oxygen",
    "category": "element",
    "shape": "atom",
    "dimensions": {"width": 2.2, "height": 2.2, "depth": 2.2},
    "material": "energy",
    "primary_color": "#4FC3F7",
    "secondary_color": "#FFB74D",
    "style": "futuristic",
    "texture_type": "glossy",
    "features": ["nucleus", "electrons", "shells"],
    "level_of_detail": "medium",
    "animation_required": False,
    "animation_type": None,
    "output_format": "glb",
    "web_optimized": True,
}


class OutputFormat(str, Enum):
    GLB = "glb"
    GLTF = "gltf"
    OBJ = "obj"
    STL = "stl"


class DetailLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class StyleType(str, Enum):
    MODERN = "modern"
    REALISTIC = "realistic"
    LOW_POLY = "low-poly"
    FUTURISTIC = "futuristic"
    MINIMAL = "minimal"
    CARTOON = "cartoon"
    INDUSTRIAL = "industrial"


class Dimensions(BaseModel):
    width: float = Field(..., gt=0, description="Width along the X axis in meters.")
    height: float = Field(..., gt=0, description="Height along the Z axis in meters.")
    depth: float = Field(..., gt=0, description="Depth along the Y axis in meters.")


class ModelRequest(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "examples": [CHAIR_EXAMPLE, CABINET_EXAMPLE, ATOM_EXAMPLE],
        }
    )

    object_name: str = Field(..., min_length=2, max_length=120)
    category: str = Field(..., min_length=2, max_length=80)
    shape: str = Field(..., min_length=2, max_length=80)
    dimensions: Dimensions
    material: str = Field(..., min_length=2, max_length=80)
    primary_color: str = Field(..., min_length=2, max_length=40)
    secondary_color: str = Field(..., min_length=2, max_length=40)
    style: StyleType
    texture_type: str = Field(..., min_length=2, max_length=80)
    features: list[str] = Field(default_factory=list)
    level_of_detail: DetailLevel
    animation_required: bool = False
    animation_type: Optional[str] = Field(default=None, max_length=80)
    output_format: OutputFormat
    web_optimized: bool = True

    @field_validator(
        "object_name",
        "category",
        "shape",
        "material",
        "primary_color",
        "secondary_color",
        "texture_type",
        "animation_type",
        mode="before",
    )
    @classmethod
    def strip_string_values(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return value
        return value.strip()

    @field_validator("features", mode="before")
    @classmethod
    def normalize_features(cls, value: Any) -> list[str]:
        if value is None:
            return []
        if not isinstance(value, list):
            raise ValueError("features must be a list of strings")

        normalized: list[str] = []
        for feature in value:
            if not isinstance(feature, str):
                raise ValueError("each feature must be a string")
            clean = feature.strip().lower()
            if clean and clean not in normalized:
                normalized.append(clean)
        return normalized

    @model_validator(mode="after")
    def validate_animation_pair(self) -> "ModelRequest":
        if self.animation_required and not self.animation_type:
            raise ValueError(
                "animation_type is required when animation_required is true"
            )
        if not self.animation_required and self.animation_type:
            self.animation_type = None
        return self


class ModelOverview(BaseModel):
    object_name: str
    category: str
    requested_shape: str
    resolved_shape: str
    preset_used: Optional[str] = None
    style: StyleType
    level_of_detail: DetailLevel
    limitations: list[str] = Field(default_factory=list)


class BaseGeometry(BaseModel):
    primitive_strategy: str
    dimensions: dict[str, float]
    subdivisions: int
    modifiers: list[str] = Field(default_factory=list)


class ComponentSpec(BaseModel):
    name: str
    primitive: str
    dimensions: dict[str, float]
    position: dict[str, float]
    material_slot: str = "base"
    segments: Optional[int] = None
    shade_smooth: bool = True
    notes: str = ""


class MaterialMapping(BaseModel):
    material_name: str
    base_color: str
    accent_color: str
    metallic: float
    roughness: float
    transmission: float
    specular: float
    notes: str


class TextureMapping(BaseModel):
    texture_type: str
    uv_strategy: str
    scale_hint: float
    notes: list[str] = Field(default_factory=list)


class PolygonRecommendation(BaseModel):
    estimated_triangle_budget: int
    target_subdivisions: int
    notes: list[str] = Field(default_factory=list)


class ExportNotes(BaseModel):
    output_format: OutputFormat
    web_optimized: bool
    notes: list[str] = Field(default_factory=list)


class PreviewMetadata(BaseModel):
    model_center: dict[str, float]
    approximate_scale: float
    bounding_box: dict[str, float]
    recommended_camera_distance: float


class ModelSpecification(BaseModel):
    model_overview: ModelOverview
    base_geometry: BaseGeometry
    component_list: list[ComponentSpec]
    material_mapping: MaterialMapping
    texture_mapping: TextureMapping
    polygon_complexity_recommendation: PolygonRecommendation
    rendering_notes: list[str] = Field(default_factory=list)
    export_notes: ExportNotes
    preview_metadata: PreviewMetadata


class SpecResponse(BaseModel):
    request_id: str
    generated_at: str
    specification: ModelSpecification


class ScriptResponse(BaseModel):
    request_id: str
    generated_at: str
    script_path: str
    export_path: str
    execution_command: str
    script_text: str
    specification: ModelSpecification


class ModelGenerationResponse(BaseModel):
    request_id: str
    generated_at: str
    status: str
    export_path: str
    script_path: str
    file_name: str
    output_format: OutputFormat
    execution_command: str
    specification: ModelSpecification


class HealthResponse(BaseModel):
    status: str
    timestamp: str
    blender_available: bool


class ErrorPayload(BaseModel):
    code: str
    message: str
    details: dict[str, Any] = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    error: ErrorPayload


WEB_APP_EXAMPLE: dict[str, Any] = {
    "object_name": "Nordic Chair",
    "category": "chair",
    "shape": "box",
    "width": 1.0,
    "height": 1.4,
    "depth": 1.0,
    "material": "wood",
    "primary_color": "#C08A5B",
    "secondary_color": "#2E4A62",
    "style": "modern",
    "texture_type": "smooth",
    "features": ["legs", "backrest"],
    "level_of_detail": "medium",
    "web_optimized": True,
}

WEB_ATOM_EXAMPLE: dict[str, Any] = {
    "object_name": "Oxygen",
    "category": "element",
    "shape": "atom",
    "width": 2.6,
    "height": 2.6,
    "depth": 2.6,
    "material": "energy",
    "primary_color": "#4FC3F7",
    "secondary_color": "#FFB74D",
    "style": "futuristic",
    "texture_type": "glossy",
    "features": ["nucleus", "shells", "electrons"],
    "level_of_detail": "medium",
    "web_optimized": True,
}


class WebMaterialType(str, Enum):
    WOOD = "wood"
    METAL = "metal"
    PLASTIC = "plastic"
    GLASS = "glass"
    CONCRETE = "concrete"
    ENERGY = "energy"


class WebStyleType(str, Enum):
    MODERN = "modern"
    REALISTIC = "realistic"
    LOW_POLY = "low-poly"
    FUTURISTIC = "futuristic"
    MINIMAL = "minimal"


class WebTextureType(str, Enum):
    SMOOTH = "smooth"
    ROUGH = "rough"
    GLOSSY = "glossy"
    MATTE = "matte"


class WebModelRequest(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={"examples": [WEB_APP_EXAMPLE, WEB_ATOM_EXAMPLE]}
    )

    object_name: str = Field(..., min_length=2, max_length=120)
    category: str = Field(..., min_length=2, max_length=40)
    shape: str = Field(..., min_length=2, max_length=40)
    width: float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    depth: float = Field(..., gt=0)
    material: WebMaterialType
    primary_color: str = Field(..., min_length=2, max_length=40)
    secondary_color: str = Field(..., min_length=2, max_length=40)
    style: WebStyleType
    texture_type: WebTextureType
    features: list[str] = Field(default_factory=list)
    level_of_detail: DetailLevel
    web_optimized: bool = True

    @field_validator(
        "object_name",
        "category",
        "shape",
        "primary_color",
        "secondary_color",
        mode="before",
    )
    @classmethod
    def normalize_web_strings(cls, value: str) -> str:
        return value.strip()

    @field_validator("features", mode="before")
    @classmethod
    def normalize_web_features(cls, value: Any) -> list[str]:
        if value is None:
            return []
        if not isinstance(value, list):
            raise ValueError("features must be a list")

        normalized: list[str] = []
        for feature in value:
            if not isinstance(feature, str):
                raise ValueError("each feature must be a string")
            cleaned = feature.strip().lower()
            if cleaned and cleaned not in normalized:
                normalized.append(cleaned)
        return normalized


class SceneVector(BaseModel):
    x: float
    y: float
    z: float


class SceneGeometry(BaseModel):
    type: str
    width: float
    height: float
    depth: float
    radial_segments: int = 16


class SceneMaterial(BaseModel):
    color: str
    metalness: float
    roughness: float
    opacity: float = 1.0
    transparent: bool = False
    emissive_color: Optional[str] = None
    emissive_intensity: float = 0.0


class SceneTransform(BaseModel):
    position: SceneVector
    rotation: SceneVector
    scale: SceneVector = Field(
        default_factory=lambda: SceneVector(x=1.0, y=1.0, z=1.0)
    )


class SceneObject(BaseModel):
    id: str
    label: str
    geometry: SceneGeometry
    material: SceneMaterial
    transform: SceneTransform
    cast_shadow: bool = True
    receive_shadow: bool = True
    metadata: dict[str, Any] = Field(default_factory=dict)


class ViewerSettings(BaseModel):
    background: str
    grid: bool = True
    auto_rotate: bool = False
    camera_position: SceneVector
    target: SceneVector
    recommended_distance: float


class ModelSceneData(BaseModel):
    object_name: str
    category: str
    resolved_shape: str
    dimensions: dict[str, float]
    material_profile: dict[str, Any]
    components: list[SceneObject]
    viewer: ViewerSettings
    notes: list[str] = Field(default_factory=list)


class ModelDataResponse(BaseModel):
    status: str
    scene: ModelSceneData


class GLBExportResponse(BaseModel):
    status: str
    file_name: str
    download_url: str
    export_path: str


class WebHealthResponse(BaseModel):
    status: str
    blender_available: bool
    timestamp: str
