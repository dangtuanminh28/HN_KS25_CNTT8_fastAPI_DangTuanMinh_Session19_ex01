from pydantic import BaseModel, ConfigDict
from typing import List, Optional

class WaybillBase(BaseModel):
    tracking_number: str
    shipping_status: str

class WaybillResponse(WaybillBase):
    id: int
    package_id: int
    model_config = ConfigDict(from_attributes=True)


class PackageBase(BaseModel):
    package_code: str
    weight: float

class PackageCreate(PackageBase):
    warehouse_id: int

class PackageUpdate(BaseModel):
    package_code: Optional[str] = None
    weight: Optional[float] = None
    warehouse_id: Optional[int] = None

class PackageResponse(PackageBase):
    id: int
    warehouse_id: int
    waybill: Optional[WaybillResponse] = None
    model_config = ConfigDict(from_attributes=True)

class WarehouseBase(BaseModel):
    warehouse_name: str
    location: str

class WarehouseCreate(WarehouseBase):
    warehouse_name: str

class WarehouseResponse(WarehouseBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class WarehouseDetailResponse(WarehouseResponse):
    packages: List[PackageResponse] = []
    model_config = ConfigDict(from_attributes=True)