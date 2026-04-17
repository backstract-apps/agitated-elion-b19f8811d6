from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AnalyticsSnapshots(BaseModel):
    id: int
    lot_id: int
    snapshot_date: str
    total_sessions: int
    total_revenue: float
    avg_session_duration_minutes: Optional[Union[int, float]]=None
    peak_hour: Optional[Union[int, float]]=None
    occupancy_rate: Optional[float]=None
    created_at: Optional[str]=None


class ReadAnalyticsSnapshots(BaseModel):
    id: int
    lot_id: int
    snapshot_date: str
    total_sessions: int
    total_revenue: float
    avg_session_duration_minutes: Optional[Union[int, float]]=None
    peak_hour: Optional[Union[int, float]]=None
    occupancy_rate: Optional[float]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class AppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any


class ReadAppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any
    class Config:
        from_attributes = True


class LotAttendants(BaseModel):
    id: int
    lot_id: int
    user_id: int
    assigned_at: Optional[str]=None


class ReadLotAttendants(BaseModel):
    id: int
    lot_id: int
    user_id: int
    assigned_at: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    id: int
    name: str
    address: str
    total_capacity: int
    hourly_rate: float
    operating_hours: Optional[str]=None
    status: str
    owner_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None


class ReadParkingLots(BaseModel):
    id: int
    name: str
    address: str
    total_capacity: int
    hourly_rate: float
    operating_hours: Optional[str]=None
    status: str
    owner_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSlots(BaseModel):
    id: int
    lot_id: int
    slot_label: str
    zone: Optional[str]=None
    slot_type: str
    status: str


class ReadParkingSlots(BaseModel):
    id: int
    lot_id: int
    slot_label: str
    zone: Optional[str]=None
    slot_type: str
    status: str
    class Config:
        from_attributes = True


class Payments(BaseModel):
    id: int
    session_id: int
    amount: float
    payment_method: Optional[str]=None
    paid_at: Optional[str]=None
    receipt_number: Optional[str]=None


class ReadPayments(BaseModel):
    id: int
    session_id: int
    amount: float
    payment_method: Optional[str]=None
    paid_at: Optional[str]=None
    receipt_number: Optional[str]=None
    class Config:
        from_attributes = True


class PricingRules(BaseModel):
    id: int
    lot_id: int
    rule_name: str
    slot_type: Optional[str]=None
    zone: Optional[str]=None
    hourly_rate: float
    applies_from_hour: Optional[Union[int, float]]=None
    applies_to_hour: Optional[Union[int, float]]=None
    is_active: int
    created_at: Optional[str]=None


class ReadPricingRules(BaseModel):
    id: int
    lot_id: int
    rule_name: str
    slot_type: Optional[str]=None
    zone: Optional[str]=None
    hourly_rate: float
    applies_from_hour: Optional[Union[int, float]]=None
    applies_to_hour: Optional[Union[int, float]]=None
    is_active: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    id: int
    slot_id: int
    driver_name: str
    plate_number: str
    start_time_dt: str
    end_time_dt: str
    status: str
    created_by_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None


class ReadReservations(BaseModel):
    id: int
    slot_id: int
    driver_name: str
    plate_number: str
    start_time_dt: str
    end_time_dt: str
    status: str
    created_by_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: int
    email: str
    password: str
    role: str
    full_name: Optional[str]=None
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    id: int
    email: str
    password: str
    role: str
    full_name: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class VehicleSessions(BaseModel):
    id: int
    slot_id: int
    plate_number: str
    check_in_dt: str
    check_out_dt: Optional[str]=None
    total_fee: float
    payment_status: str
    session_type: str
    reservation_id: Optional[Union[int, float]]=None
    attendant_user_id: Optional[Union[int, float]]=None


class ReadVehicleSessions(BaseModel):
    id: int
    slot_id: int
    plate_number: str
    check_in_dt: str
    check_out_dt: Optional[str]=None
    total_fee: float
    payment_status: str
    session_type: str
    reservation_id: Optional[Union[int, float]]=None
    attendant_user_id: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostAnalyticsSnapshots(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    snapshot_date: str = Field(..., max_length=100)
    total_sessions: Union[int, float] = Field(...)
    total_revenue: Any = Field(...)
    avg_session_duration_minutes: Optional[Union[int, float]]=None
    peak_hour: Optional[Union[int, float]]=None
    occupancy_rate: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnalyticsSnapshotsId(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    snapshot_date: str = Field(..., max_length=100)
    total_sessions: Union[int, float] = Field(...)
    total_revenue: Any = Field(...)
    avg_session_duration_minutes: Optional[Union[int, float]]=None
    peak_hour: Optional[Union[int, float]]=None
    occupancy_rate: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSlots(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    slot_label: str = Field(..., max_length=20)
    zone: Optional[str]=None
    slot_type: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)

    class Config:
        from_attributes = True



class PutParkingSlotsId(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    slot_label: str = Field(..., max_length=20)
    zone: Optional[str]=None
    slot_type: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)

    class Config:
        from_attributes = True



class PostAppUserAnalytics(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutAppUserAnalyticsId(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=255)
    total_capacity: Union[int, float] = Field(...)
    hourly_rate: Any = Field(...)
    operating_hours: Optional[str]=None
    status: str = Field(..., max_length=20)
    owner_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    address: str = Field(..., max_length=255)
    total_capacity: Union[int, float] = Field(...)
    hourly_rate: Any = Field(...)
    operating_hours: Optional[str]=None
    status: str = Field(..., max_length=20)
    owner_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLotAttendants(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    assigned_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLotAttendantsId(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    assigned_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPricingRules(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    rule_name: str = Field(..., max_length=100)
    slot_type: Optional[str]=None
    zone: Optional[str]=None
    hourly_rate: Any = Field(...)
    applies_from_hour: Optional[Union[int, float]]=None
    applies_to_hour: Optional[Union[int, float]]=None
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPricingRulesId(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Union[int, float] = Field(...)
    rule_name: str = Field(..., max_length=100)
    slot_type: Optional[str]=None
    zone: Optional[str]=None
    hourly_rate: Any = Field(...)
    applies_from_hour: Optional[Union[int, float]]=None
    applies_to_hour: Optional[Union[int, float]]=None
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: str = Field(..., max_length=20)
    full_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: str = Field(..., max_length=20)
    full_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    payment_method: Optional[str]=None
    paid_at: Optional[str]=None
    receipt_number: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    payment_method: Optional[str]=None
    paid_at: Optional[str]=None
    receipt_number: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    id: Union[int, float] = Field(...)
    slot_id: Union[int, float] = Field(...)
    driver_name: str = Field(..., max_length=100)
    plate_number: str = Field(..., max_length=20)
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    created_by_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: Union[int, float] = Field(...)
    slot_id: Union[int, float] = Field(...)
    driver_name: str = Field(..., max_length=100)
    plate_number: str = Field(..., max_length=20)
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    created_by_user_id: Optional[Union[int, float]]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicleSessions(BaseModel):
    id: Union[int, float] = Field(...)
    slot_id: Union[int, float] = Field(...)
    plate_number: str = Field(..., max_length=20)
    check_in_dt: str = Field(..., max_length=100)
    check_out_dt: Optional[str]=None
    total_fee: Any = Field(...)
    payment_status: str = Field(..., max_length=20)
    session_type: str = Field(..., max_length=20)
    reservation_id: Optional[Union[int, float]]=None
    attendant_user_id: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutVehicleSessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    slot_id: Union[int, float] = Field(...)
    plate_number: str = Field(..., max_length=20)
    check_in_dt: str = Field(..., max_length=100)
    check_out_dt: Optional[str]=None
    total_fee: Any = Field(...)
    payment_status: str = Field(..., max_length=20)
    session_type: str = Field(..., max_length=20)
    reservation_id: Optional[Union[int, float]]=None
    attendant_user_id: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAnalyticsSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_analytics_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalyticsSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analytics_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSlotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for get_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLotAttendantsIdQueryParams(BaseModel):
    """Query parameter validation for get_lot_attendants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLotAttendantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lot_attendants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPricingRulesIdQueryParams(BaseModel):
    """Query parameter validation for get_pricing_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSlotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehicleSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicle_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePricingRulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_pricing_rules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehicleSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicle_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
