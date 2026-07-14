from sqlalchemy import Table, Column, Integer, ForeignKey, String, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from typing import List, Optional

package_truck = Table(
    "package_truck",
    Base.metadata,
    Column(
        "package_id", 
        Integer, 
        ForeignKey("packages.id", ondelete="CASCADE"), 
        primary_key=True
    ),
    Column(
        "truck_id", 
        Integer, 
        ForeignKey("trucks.id", ondelete="CASCADE"), 
        primary_key=True
    )
)



class Warehouse(Base):
    __tablename__ = "warehouses"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    warehouse_name: Mapped[str] = mapped_column(String(100), nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)

    packages: Mapped[List["Package"]] = relationship(
        "Package", 
        back_populates="warehouse"
    )


class Package(Base):
    __tablename__ = "packages"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    package_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    weight: Mapped[float] = mapped_column(Float, nullable=False)
    
    warehouse_id: Mapped[int] = mapped_column(
        ForeignKey("warehouses.id", ondelete="RESTRICT"), 
        nullable=False
    )

    warehouse: Mapped["Warehouse"] = relationship(
        "Warehouse", 
        back_populates="packages"
    )


    waybill: Mapped[Optional["Waybill"]] = relationship(
        "Waybill", 
        back_populates="package", 
        uselist=False
    )

    trucks: Mapped[List["Truck"]] = relationship(
        "Truck", 
        secondary=package_truck, 
        back_populates="packages"
    )



class Waybill(Base):
    __tablename__ = "waybills"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tracking_number: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    shipping_status: Mapped[str] = mapped_column(String(50), nullable=False)

    package_id: Mapped[int] = mapped_column(
        ForeignKey("packages.id", ondelete="CASCADE"), 
        unique=True, 
        nullable=False
    )

    package: Mapped["Package"] = relationship(
        "Package", 
        back_populates="waybill"
    )



class Truck(Base):
    __tablename__ = "trucks"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    license_plate: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)

    packages: Mapped[List["Package"]] = relationship(
        "Package", 
        secondary=package_truck, 
        back_populates="trucks"
    )