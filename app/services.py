from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Warehouse, Package, Waybill
from app.schemas import WarehouseCreate, PackageUpdate

router = APIRouter()


@router.post("/warehouses", status_code=201)
def create_warehouse_ser(warehouse_model: WarehouseCreate, db: Session = Depends(get_db)):
    new_warehouse = Warehouse(
        warehouse_name=warehouse_model.warehouse_name,
        location=warehouse_model.location
    )
    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)
    return {
        "message": "Tạo nhà kho thành công!",
        "data": new_warehouse
    }

@router.get("/warehouses/{warehouse_id}")
def get_warehouse_by_id(warehouse_id: int, db: Session = Depends(get_db)):
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Nhà kho không tồn tại!"
        )
    return {
        "message": "Lấy chi tiết nhà kho thành công!",
        "data": warehouse
    }

@router.patch("/packages/{package_id}")
def update_package(package_id: int, package_model: PackageUpdate, db: Session = Depends(get_db)):
    package = db.query(Package).filter(Package.id == package_id).first()
    if not package:
        raise HTTPException(
            status_code=404,
            detail="Kiện hàng không tồn tại!"
        )
    if package_model.package_code is not None:
        package.package_code = package_model.package_code
    if package_model.weight is not None:
        package.weight = package_model.weight
    if package_model.warehouse_id is not None:
        package.warehouse_id = package_model.warehouse_id

    db.commit()
    db.refresh(package)
    return {
        "message": "Cập nhật kiện hàng thành công!",
        "data": package
    }

@router.delete("/waybills/{waybill_id}")
def delete_waybill(waybill_id: int, db: Session = Depends(get_db)):
    waybill = db.query(Waybill).filter(Waybill.id == waybill_id).first()
    if not waybill:
        raise HTTPException(
            status_code=404,
            detail="Vận đơn không tồn tại!"
        )

    db.delete(waybill)
    db.commit()
    return {
        "message": f"Xóa vận đơn ID {waybill_id} thành công!"
    }