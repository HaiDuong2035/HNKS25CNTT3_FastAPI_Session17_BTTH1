from sqlalchemy import Column, Integer, String, Float, Table, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

package_truck = Table(
    'package_truck',
    Base.metadata,
    Column('package_id', Integer, ForeignKey('package.id'), primary_key=True),
    Column('truck_id', Integer, ForeignKey('truck.id'), primary_key=True)
)

class WarehouseModel(Base):
    __tablename__='warehouse'
    id = Column(Integer, primary_key=True)
    warehouse_name = Column(String(255))
    location = Column(String(255))

    package = relationship(
        'PackageModel',
        back_populates='warehouse'
    )

class PackageModel(Base):
    __tablename__='package'
    id = Column(Integer, primary_key=True)
    package_code = Column(String(255), unique=True)
    weight = Column(Float)
    warehouse_id = Column(Integer, ForeignKey('warehouse.id'))

    warehouse = relationship(
        'WarehouseModel',
        back_populates='package'
    )

    waybill = relationship(
        'WaybillModel',
        back_populates='package',
        uselist=False
    )

    truck = relationship(
        'TruckModel',
        package_truck,
        back_populates='package'
    )

class WaybillModel(Base):
    __tablename__='waybill'
    id = Column(Integer, primary_key=True)
    tracking_number = Column(String(255))
    shipping_status = Column(String(255))
    package_id = Column(Integer, ForeignKey('package.id'), unique=True)

    package = relationship(
        'PackageModel',
        back_populates='waybill'
    )

class TruckModel(Base):
    __tablename__='truck'
    id = Column(Integer, primary_key=True)
    license_plate = Column(String(255))

    package = relationship(
        'PackageModel',
        package_truck,
        back_populates='truck'
    )