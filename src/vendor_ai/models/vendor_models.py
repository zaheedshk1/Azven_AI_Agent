from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class VendorType(str, Enum):
    MANUFACTURER = "MANUFACTURER"
    WHOLESALER = "WHOLESALER"
    RETAILER = "RETAILER"
    FABRICATOR = "FABRICATOR"
    DISTRIBUTOR = "DISTRIBUTOR"

class PricingTier(str, Enum):
    BUDGET = "BUDGET"
    PREMIUM = "PREMIUM"
    LUXURY = "LUXURY"

class VendorProfile(BaseModel):
    id: str
    name: str
    type: VendorType
    tier: PricingTier
    specialties: List[str] = Field(default_factory=list)
    brands: List[str] = Field(default_factory=list)
    location: str
    reliability_score: float = 0.9
    metadata: Dict[str, Any] = Field(default_factory=dict)

class ProductAnalysis(BaseModel):
    category: str
    subcategory: str
    material: str
    finish: str
    durability: str
    maintenance_level: str
    pricing_tier: PricingTier
    warranty_years: float
    moisture_resistance: bool
    sustainability_score: float
    compatibility_tags: List[str]
    lead_time_days: int

class ProductMetadata(BaseModel):
    id: str
    name: str
    vendor_id: str
    analysis: ProductAnalysis
    specifications: Dict[str, Any] = Field(default_factory=dict)

class MaterialClassification(BaseModel):
    id: str
    name: str
    category: str
    base_material: str
    finish_options: List[str]
    properties: Dict[str, Any]

class BrandTier(str, Enum):
    LUXURY = "LUXURY"
    PREMIUM = "PREMIUM"
    BUDGET = "BUDGET"
    REGIONAL = "REGIONAL"
    IMPORTED = "IMPORTED"

class BrandInfo(BaseModel):
    id: str
    name: str
    tier: BrandTier
    origin: str
    primary_categories: List[str]

class ProcurementStage(str, Enum):
    SPECIFICATION = "SPECIFICATION"
    QUOTATION = "QUOTATION"
    ORDER_PLACED = "ORDER_PLACED"
    MANUFACTURING = "MANUFACTURING"
    QUALITY_CHECK = "QUALITY_CHECK"
    DISPATCHED = "DISPATCHED"
    IN_TRANSIT = "IN_TRANSIT"
    SITE_RECEIVED = "SITE_RECEIVED"
    INSTALLATION = "INSTALLATION"
    COMPLETED = "COMPLETED"

class LeadTimeInfo(BaseModel):
    manufacturing_days: int
    transit_days: int
    buffer_days: int
    total_estimated_days: int
    is_imported: bool = False
    custom_fabrication: bool = False

class DeliveryDependency(BaseModel):
    item_id: str
    dependent_on_item_id: str
    dependency_type: str # e.g., "INSTALL_AFTER", "DELIVER_BEFORE"
    status: str = "PENDING"

class InstallationReadiness(BaseModel):
    item_id: str
    required_stage: str # e.g., "FLOORING_DONE", "CIVIL_DONE"
    is_ready: bool = False
    blockers: List[str] = Field(default_factory=list)

class ProcurementRisk(BaseModel):
    risk_level: str # LOW, MEDIUM, HIGH, CRITICAL
    risk_type: str # DELAY, STOCK, LOGISTICS, QUALITY
    description: str
    mitigation_strategy: str

class WorkflowTrace(BaseModel):
    id: str
    action: str
    logic_chain: List[str]
    dependencies_checked: List[str] = Field(default_factory=list)
    risks_identified: List[str] = Field(default_factory=list)
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ProcurementTrace(BaseModel):
    id: str
    action: str
    subject_id: str
    logic_chain: List[str]
    confidence: float
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
