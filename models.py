from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class AnalyticsSnapshots(Base):
    __tablename__ = "analytics_snapshots"

    id = Column(Integer, primary_key=True)
    lot_id = Column(Integer)
    snapshot_date = Column(String)
    total_sessions = Column(Integer)
    total_revenue = Column(Float)
    avg_session_duration_minutes = Column(Integer, nullable=True)
    peak_hour = Column(Integer, nullable=True)
    occupancy_rate = Column(Float, nullable=True)
    created_at = Column(String, nullable=True)


class AppUserAnalytics(Base):
    __tablename__ = "app_user_analytics"

    id = Column(Integer, primary_key=True)
    session_id = Column(String)
    action = Column(String)
    version = Column(String, nullable=True)
    timestamp = Column(DateTime, server_default=text_sql("now()"))
    user_agent = Column(String, nullable=True)
    locale = Column(String, nullable=True)
    location = Column(String, nullable=True)
    referrer = Column(String, nullable=True)
    pathname = Column(String, nullable=True)
    href = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=text_sql("now()"))


class LotAttendants(Base):
    __tablename__ = "lot_attendants"

    id = Column(Integer, primary_key=True)
    lot_id = Column(Integer)
    user_id = Column(Integer)
    assigned_at = Column(String, nullable=True)


class ParkingLots(Base):
    __tablename__ = "parking_lots"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    address = Column(String)
    total_capacity = Column(Integer)
    hourly_rate = Column(Float)
    operating_hours = Column(String, nullable=True)
    status = Column(String)
    owner_user_id = Column(Integer, nullable=True)
    created_at = Column(String, nullable=True)


class ParkingSlots(Base):
    __tablename__ = "parking_slots"

    id = Column(Integer, primary_key=True)
    lot_id = Column(Integer)
    slot_label = Column(String)
    zone = Column(String, nullable=True)
    slot_type = Column(String)
    status = Column(String)


class Payments(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer)
    amount = Column(Float)
    payment_method = Column(String, nullable=True)
    paid_at = Column(String, nullable=True)
    receipt_number = Column(String, nullable=True)


class PricingRules(Base):
    __tablename__ = "pricing_rules"

    id = Column(Integer, primary_key=True)
    lot_id = Column(Integer)
    rule_name = Column(String)
    slot_type = Column(String, nullable=True)
    zone = Column(String, nullable=True)
    hourly_rate = Column(Float)
    applies_from_hour = Column(Integer, nullable=True)
    applies_to_hour = Column(Integer, nullable=True)
    is_active = Column(Integer)
    created_at = Column(String, nullable=True)


class Reservations(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True)
    slot_id = Column(Integer)
    driver_name = Column(String)
    plate_number = Column(String)
    start_time_dt = Column(String)
    end_time_dt = Column(String)
    status = Column(String)
    created_by_user_id = Column(Integer, nullable=True)
    created_at = Column(String, nullable=True)


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String)
    password = Column(String)
    role = Column(String)
    full_name = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class VehicleSessions(Base):
    __tablename__ = "vehicle_sessions"

    id = Column(Integer, primary_key=True)
    slot_id = Column(Integer)
    plate_number = Column(String)
    check_in_dt = Column(String)
    check_out_dt = Column(String, nullable=True)
    total_fee = Column(Float)
    payment_status = Column(String)
    session_type = Column(String)
    reservation_id = Column(Integer, nullable=True)
    attendant_user_id = Column(Integer, nullable=True)


