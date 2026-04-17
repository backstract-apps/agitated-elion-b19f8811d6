from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_analytics_snapshots(request: Request, db: Session):

    query = db.query(models.AnalyticsSnapshots)

    analytics_snapshots_all = query.all()
    analytics_snapshots_all = (
        [new_data.to_dict() for new_data in analytics_snapshots_all]
        if analytics_snapshots_all
        else analytics_snapshots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_snapshots_all": analytics_snapshots_all},
    }
    return res


async def get_analytics_snapshots_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AnalyticsSnapshots)
    query = query.filter(and_(models.AnalyticsSnapshots.id == id))

    analytics_snapshots_one = query.first()

    analytics_snapshots_one = (
        (
            analytics_snapshots_one.to_dict()
            if hasattr(analytics_snapshots_one, "to_dict")
            else vars(analytics_snapshots_one)
        )
        if analytics_snapshots_one
        else analytics_snapshots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_snapshots_one": analytics_snapshots_one},
    }
    return res


async def post_analytics_snapshots(
    request: Request,
    db: Session,
    raw_data: schemas.PostAnalyticsSnapshots,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    snapshot_date: str = convert_to_datetime(raw_data.snapshot_date)
    total_sessions: Union[int, float] = raw_data.total_sessions
    total_revenue: float = raw_data.total_revenue
    avg_session_duration_minutes: Union[int, float] = (
        raw_data.avg_session_duration_minutes
    )
    peak_hour: Union[int, float] = raw_data.peak_hour
    occupancy_rate: float = raw_data.occupancy_rate
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "lot_id": lot_id,
        "peak_hour": peak_hour,
        "created_at": created_at,
        "snapshot_date": snapshot_date,
        "total_revenue": total_revenue,
        "occupancy_rate": occupancy_rate,
        "total_sessions": total_sessions,
        "avg_session_duration_minutes": avg_session_duration_minutes,
    }
    new_analytics_snapshots = models.AnalyticsSnapshots(**record_to_be_added)
    db.add(new_analytics_snapshots)
    db.commit()
    db.refresh(new_analytics_snapshots)
    analytics_snapshots_inserted_record = new_analytics_snapshots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "analytics_snapshots_inserted_record": analytics_snapshots_inserted_record
        },
    }
    return res


async def put_analytics_snapshots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAnalyticsSnapshotsId,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    snapshot_date: str = convert_to_datetime(raw_data.snapshot_date)
    total_sessions: Union[int, float] = raw_data.total_sessions
    total_revenue: float = raw_data.total_revenue
    avg_session_duration_minutes: Union[int, float] = (
        raw_data.avg_session_duration_minutes
    )
    peak_hour: Union[int, float] = raw_data.peak_hour
    occupancy_rate: float = raw_data.occupancy_rate
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AnalyticsSnapshots)
    query = query.filter(and_(models.AnalyticsSnapshots.id == id))
    analytics_snapshots_edited_record = query.first()

    if analytics_snapshots_edited_record:
        for key, value in {
            "id": id,
            "lot_id": lot_id,
            "peak_hour": peak_hour,
            "created_at": created_at,
            "snapshot_date": snapshot_date,
            "total_revenue": total_revenue,
            "occupancy_rate": occupancy_rate,
            "total_sessions": total_sessions,
            "avg_session_duration_minutes": avg_session_duration_minutes,
        }.items():
            setattr(analytics_snapshots_edited_record, key, value)

        db.commit()

        db.refresh(analytics_snapshots_edited_record)

        analytics_snapshots_edited_record = (
            analytics_snapshots_edited_record.to_dict()
            if hasattr(analytics_snapshots_edited_record, "to_dict")
            else vars(analytics_snapshots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "analytics_snapshots_edited_record": analytics_snapshots_edited_record
        },
    }
    return res


async def delete_analytics_snapshots_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AnalyticsSnapshots)
    query = query.filter(and_(models.AnalyticsSnapshots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analytics_snapshots_deleted = record_to_delete.to_dict()
    else:
        analytics_snapshots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_snapshots_deleted": analytics_snapshots_deleted},
    }
    return res


async def get_parking_slots(request: Request, db: Session):

    query = db.query(models.ParkingSlots)

    parking_slots_all = query.all()
    parking_slots_all = (
        [new_data.to_dict() for new_data in parking_slots_all]
        if parking_slots_all
        else parking_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_all": parking_slots_all},
    }
    return res


async def get_parking_slots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    parking_slots_one = query.first()

    parking_slots_one = (
        (
            parking_slots_one.to_dict()
            if hasattr(parking_slots_one, "to_dict")
            else vars(parking_slots_one)
        )
        if parking_slots_one
        else parking_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_one": parking_slots_one},
    }
    return res


async def post_parking_slots(
    request: Request,
    db: Session,
    raw_data: schemas.PostParkingSlots,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    slot_label: str = raw_data.slot_label
    zone: str = raw_data.zone
    slot_type: str = raw_data.slot_type
    status: str = raw_data.status

    record_to_be_added = {
        "id": id,
        "zone": zone,
        "lot_id": lot_id,
        "status": status,
        "slot_type": slot_type,
        "slot_label": slot_label,
    }
    new_parking_slots = models.ParkingSlots(**record_to_be_added)
    db.add(new_parking_slots)
    db.commit()
    db.refresh(new_parking_slots)
    parking_slots_inserted_record = new_parking_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_inserted_record": parking_slots_inserted_record},
    }
    return res


async def put_parking_slots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutParkingSlotsId,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    slot_label: str = raw_data.slot_label
    zone: str = raw_data.zone
    slot_type: str = raw_data.slot_type
    status: str = raw_data.status

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))
    parking_slots_edited_record = query.first()

    if parking_slots_edited_record:
        for key, value in {
            "id": id,
            "zone": zone,
            "lot_id": lot_id,
            "status": status,
            "slot_type": slot_type,
            "slot_label": slot_label,
        }.items():
            setattr(parking_slots_edited_record, key, value)

        db.commit()

        db.refresh(parking_slots_edited_record)

        parking_slots_edited_record = (
            parking_slots_edited_record.to_dict()
            if hasattr(parking_slots_edited_record, "to_dict")
            else vars(parking_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_edited_record": parking_slots_edited_record},
    }
    return res


async def get_app_user_analytics(request: Request, db: Session):

    query = db.query(models.AppUserAnalytics)

    app_user_analytics_all = query.all()
    app_user_analytics_all = (
        [new_data.to_dict() for new_data in app_user_analytics_all]
        if app_user_analytics_all
        else app_user_analytics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_all": app_user_analytics_all},
    }
    return res


async def get_app_user_analytics_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AppUserAnalytics)
    query = query.filter(and_(models.AppUserAnalytics.id == id))

    app_user_analytics_one = query.first()

    app_user_analytics_one = (
        (
            app_user_analytics_one.to_dict()
            if hasattr(app_user_analytics_one, "to_dict")
            else vars(app_user_analytics_one)
        )
        if app_user_analytics_one
        else app_user_analytics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_one": app_user_analytics_one},
    }
    return res


async def post_app_user_analytics(
    request: Request,
    db: Session,
    raw_data: schemas.PostAppUserAnalytics,
):
    id: Union[int, float] = raw_data.id
    session_id: str = raw_data.session_id
    action: str = raw_data.action
    version: str = raw_data.version
    timestamp: str = raw_data.timestamp
    user_agent: str = raw_data.user_agent
    locale: str = raw_data.locale
    location: str = raw_data.location
    referrer: str = raw_data.referrer
    pathname: str = raw_data.pathname
    href: str = raw_data.href
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "href": href,
        "action": action,
        "locale": locale,
        "version": version,
        "location": location,
        "pathname": pathname,
        "referrer": referrer,
        "timestamp": timestamp,
        "created_at": created_at,
        "session_id": session_id,
        "user_agent": user_agent,
    }
    new_app_user_analytics = models.AppUserAnalytics(**record_to_be_added)
    db.add(new_app_user_analytics)
    db.commit()
    db.refresh(new_app_user_analytics)
    app_user_analytics_inserted_record = new_app_user_analytics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "app_user_analytics_inserted_record": app_user_analytics_inserted_record
        },
    }
    return res


async def put_app_user_analytics_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAppUserAnalyticsId,
):
    id: Union[int, float] = raw_data.id
    session_id: str = raw_data.session_id
    action: str = raw_data.action
    version: str = raw_data.version
    timestamp: str = raw_data.timestamp
    user_agent: str = raw_data.user_agent
    locale: str = raw_data.locale
    location: str = raw_data.location
    referrer: str = raw_data.referrer
    pathname: str = raw_data.pathname
    href: str = raw_data.href
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AppUserAnalytics)
    query = query.filter(and_(models.AppUserAnalytics.id == id))
    app_user_analytics_edited_record = query.first()

    if app_user_analytics_edited_record:
        for key, value in {
            "id": id,
            "href": href,
            "action": action,
            "locale": locale,
            "version": version,
            "location": location,
            "pathname": pathname,
            "referrer": referrer,
            "timestamp": timestamp,
            "created_at": created_at,
            "session_id": session_id,
            "user_agent": user_agent,
        }.items():
            setattr(app_user_analytics_edited_record, key, value)

        db.commit()

        db.refresh(app_user_analytics_edited_record)

        app_user_analytics_edited_record = (
            app_user_analytics_edited_record.to_dict()
            if hasattr(app_user_analytics_edited_record, "to_dict")
            else vars(app_user_analytics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_edited_record": app_user_analytics_edited_record},
    }
    return res


async def delete_app_user_analytics_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AppUserAnalytics)
    query = query.filter(and_(models.AppUserAnalytics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        app_user_analytics_deleted = record_to_delete.to_dict()
    else:
        app_user_analytics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_deleted": app_user_analytics_deleted},
    }
    return res


async def get_parking_lots(request: Request, db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def get_parking_lots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def post_parking_lots(
    request: Request,
    db: Session,
    raw_data: schemas.PostParkingLots,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: Union[int, float] = raw_data.total_capacity
    hourly_rate: float = raw_data.hourly_rate
    operating_hours: str = raw_data.operating_hours
    status: str = raw_data.status
    owner_user_id: Union[int, float] = raw_data.owner_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "name": name,
        "status": status,
        "address": address,
        "created_at": created_at,
        "hourly_rate": hourly_rate,
        "owner_user_id": owner_user_id,
        "total_capacity": total_capacity,
        "operating_hours": operating_hours,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def put_parking_lots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutParkingLotsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: Union[int, float] = raw_data.total_capacity
    hourly_rate: float = raw_data.hourly_rate
    operating_hours: str = raw_data.operating_hours
    status: str = raw_data.status
    owner_user_id: Union[int, float] = raw_data.owner_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "address": address,
            "created_at": created_at,
            "hourly_rate": hourly_rate,
            "owner_user_id": owner_user_id,
            "total_capacity": total_capacity,
            "operating_hours": operating_hours,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()

        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_parking_lots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_lot_attendants(request: Request, db: Session):

    query = db.query(models.LotAttendants)

    lot_attendants_all = query.all()
    lot_attendants_all = (
        [new_data.to_dict() for new_data in lot_attendants_all]
        if lot_attendants_all
        else lot_attendants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lot_attendants_all": lot_attendants_all},
    }
    return res


async def get_lot_attendants_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.LotAttendants)
    query = query.filter(and_(models.LotAttendants.id == id))

    lot_attendants_one = query.first()

    lot_attendants_one = (
        (
            lot_attendants_one.to_dict()
            if hasattr(lot_attendants_one, "to_dict")
            else vars(lot_attendants_one)
        )
        if lot_attendants_one
        else lot_attendants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lot_attendants_one": lot_attendants_one},
    }
    return res


async def post_lot_attendants(
    request: Request,
    db: Session,
    raw_data: schemas.PostLotAttendants,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    user_id: Union[int, float] = raw_data.user_id
    assigned_at: str = convert_to_datetime(raw_data.assigned_at)

    record_to_be_added = {
        "id": id,
        "lot_id": lot_id,
        "user_id": user_id,
        "assigned_at": assigned_at,
    }
    new_lot_attendants = models.LotAttendants(**record_to_be_added)
    db.add(new_lot_attendants)
    db.commit()
    db.refresh(new_lot_attendants)
    lot_attendants_inserted_record = new_lot_attendants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lot_attendants_inserted_record": lot_attendants_inserted_record},
    }
    return res


async def put_lot_attendants_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLotAttendantsId,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    user_id: Union[int, float] = raw_data.user_id
    assigned_at: str = convert_to_datetime(raw_data.assigned_at)

    query = db.query(models.LotAttendants)
    query = query.filter(and_(models.LotAttendants.id == id))
    lot_attendants_edited_record = query.first()

    if lot_attendants_edited_record:
        for key, value in {
            "id": id,
            "lot_id": lot_id,
            "user_id": user_id,
            "assigned_at": assigned_at,
        }.items():
            setattr(lot_attendants_edited_record, key, value)

        db.commit()

        db.refresh(lot_attendants_edited_record)

        lot_attendants_edited_record = (
            lot_attendants_edited_record.to_dict()
            if hasattr(lot_attendants_edited_record, "to_dict")
            else vars(lot_attendants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lot_attendants_edited_record": lot_attendants_edited_record},
    }
    return res


async def delete_lot_attendants_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.LotAttendants)
    query = query.filter(and_(models.LotAttendants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lot_attendants_deleted = record_to_delete.to_dict()
    else:
        lot_attendants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lot_attendants_deleted": lot_attendants_deleted},
    }
    return res


async def get_pricing_rules(request: Request, db: Session):

    query = db.query(models.PricingRules)

    pricing_rules_all = query.all()
    pricing_rules_all = (
        [new_data.to_dict() for new_data in pricing_rules_all]
        if pricing_rules_all
        else pricing_rules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pricing_rules_all": pricing_rules_all},
    }
    return res


async def get_pricing_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PricingRules)
    query = query.filter(and_(models.PricingRules.id == id))

    pricing_rules_one = query.first()

    pricing_rules_one = (
        (
            pricing_rules_one.to_dict()
            if hasattr(pricing_rules_one, "to_dict")
            else vars(pricing_rules_one)
        )
        if pricing_rules_one
        else pricing_rules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pricing_rules_one": pricing_rules_one},
    }
    return res


async def post_pricing_rules(
    request: Request,
    db: Session,
    raw_data: schemas.PostPricingRules,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    rule_name: str = raw_data.rule_name
    slot_type: str = raw_data.slot_type
    zone: str = raw_data.zone
    hourly_rate: float = raw_data.hourly_rate
    applies_from_hour: Union[int, float] = raw_data.applies_from_hour
    applies_to_hour: Union[int, float] = raw_data.applies_to_hour
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "zone": zone,
        "lot_id": lot_id,
        "is_active": is_active,
        "rule_name": rule_name,
        "slot_type": slot_type,
        "created_at": created_at,
        "hourly_rate": hourly_rate,
        "applies_to_hour": applies_to_hour,
        "applies_from_hour": applies_from_hour,
    }
    new_pricing_rules = models.PricingRules(**record_to_be_added)
    db.add(new_pricing_rules)
    db.commit()
    db.refresh(new_pricing_rules)
    pricing_rules_inserted_record = new_pricing_rules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pricing_rules_inserted_record": pricing_rules_inserted_record},
    }
    return res


async def put_pricing_rules_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPricingRulesId,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    rule_name: str = raw_data.rule_name
    slot_type: str = raw_data.slot_type
    zone: str = raw_data.zone
    hourly_rate: float = raw_data.hourly_rate
    applies_from_hour: Union[int, float] = raw_data.applies_from_hour
    applies_to_hour: Union[int, float] = raw_data.applies_to_hour
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.PricingRules)
    query = query.filter(and_(models.PricingRules.id == id))
    pricing_rules_edited_record = query.first()

    if pricing_rules_edited_record:
        for key, value in {
            "id": id,
            "zone": zone,
            "lot_id": lot_id,
            "is_active": is_active,
            "rule_name": rule_name,
            "slot_type": slot_type,
            "created_at": created_at,
            "hourly_rate": hourly_rate,
            "applies_to_hour": applies_to_hour,
            "applies_from_hour": applies_from_hour,
        }.items():
            setattr(pricing_rules_edited_record, key, value)

        db.commit()

        db.refresh(pricing_rules_edited_record)

        pricing_rules_edited_record = (
            pricing_rules_edited_record.to_dict()
            if hasattr(pricing_rules_edited_record, "to_dict")
            else vars(pricing_rules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pricing_rules_edited_record": pricing_rules_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "role": role,
        "email": email,
        "password": password,
        "full_name": full_name,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "full_name": full_name,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_payments(request: Request, db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    id: Union[int, float] = raw_data.id
    session_id: Union[int, float] = raw_data.session_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    paid_at: str = convert_to_datetime(raw_data.paid_at)
    receipt_number: str = raw_data.receipt_number

    record_to_be_added = {
        "id": id,
        "amount": amount,
        "paid_at": paid_at,
        "session_id": session_id,
        "payment_method": payment_method,
        "receipt_number": receipt_number,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsId,
):
    id: Union[int, float] = raw_data.id
    session_id: Union[int, float] = raw_data.session_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    paid_at: str = convert_to_datetime(raw_data.paid_at)
    receipt_number: str = raw_data.receipt_number

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "paid_at": paid_at,
            "session_id": session_id,
            "payment_method": payment_method,
            "receipt_number": receipt_number,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_reservations(request: Request, db: Session):

    query = db.query(models.Reservations)

    reservations_all = query.all()
    reservations_all = (
        [new_data.to_dict() for new_data in reservations_all]
        if reservations_all
        else reservations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_all": reservations_all},
    }
    return res


async def get_reservations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    reservations_one = query.first()

    reservations_one = (
        (
            reservations_one.to_dict()
            if hasattr(reservations_one, "to_dict")
            else vars(reservations_one)
        )
        if reservations_one
        else reservations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_one": reservations_one},
    }
    return res


async def post_reservations(
    request: Request,
    db: Session,
    raw_data: schemas.PostReservations,
):
    id: Union[int, float] = raw_data.id
    slot_id: Union[int, float] = raw_data.slot_id
    driver_name: str = raw_data.driver_name
    plate_number: str = raw_data.plate_number
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    status: str = raw_data.status
    created_by_user_id: Union[int, float] = raw_data.created_by_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "status": status,
        "slot_id": slot_id,
        "created_at": created_at,
        "driver_name": driver_name,
        "end_time_dt": end_time_dt,
        "plate_number": plate_number,
        "start_time_dt": start_time_dt,
        "created_by_user_id": created_by_user_id,
    }
    new_reservations = models.Reservations(**record_to_be_added)
    db.add(new_reservations)
    db.commit()
    db.refresh(new_reservations)
    reservations_inserted_record = new_reservations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_inserted_record": reservations_inserted_record},
    }
    return res


async def put_reservations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReservationsId,
):
    id: Union[int, float] = raw_data.id
    slot_id: Union[int, float] = raw_data.slot_id
    driver_name: str = raw_data.driver_name
    plate_number: str = raw_data.plate_number
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    status: str = raw_data.status
    created_by_user_id: Union[int, float] = raw_data.created_by_user_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))
    reservations_edited_record = query.first()

    if reservations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "slot_id": slot_id,
            "created_at": created_at,
            "driver_name": driver_name,
            "end_time_dt": end_time_dt,
            "plate_number": plate_number,
            "start_time_dt": start_time_dt,
            "created_by_user_id": created_by_user_id,
        }.items():
            setattr(reservations_edited_record, key, value)

        db.commit()

        db.refresh(reservations_edited_record)

        reservations_edited_record = (
            reservations_edited_record.to_dict()
            if hasattr(reservations_edited_record, "to_dict")
            else vars(reservations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_edited_record": reservations_edited_record},
    }
    return res


async def delete_reservations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reservations_deleted = record_to_delete.to_dict()
    else:
        reservations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_deleted": reservations_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzaGl2YW0uc3JpdmFzdGF2YUBub3Zvc3RhY2suY29tIiwgInVzZXJfaWQiOiAiNzk0ZjFlMzZjNmMzNDRjMzk3ODIwN2ZmMjRkOGFkNzgiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjEwMSIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiNzk0ZjFlMzZjNmMzNDRjMzk3ODIwN2ZmMjRkOGFkNzgiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzY5MjM4ODIsICJleHBpcnlfdGltZSI6IDE3NzY5MjM4ODJ9XOKlN1BrGdmiiFxeMG-ykhlPwSpWAlC6CNhX-fIdlP5jNe9h3nov77ACUXNIa6fWwd0Xn142PkQzDKH83fsIAg",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api-release.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_ab5e0e98fed3439b940aa5265b31dc44",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def delete_parking_slots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_slots_deleted = record_to_delete.to_dict()
    else:
        parking_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_deleted": parking_slots_deleted},
    }
    return res


async def get_vehicle_sessions(request: Request, db: Session):

    query = db.query(models.VehicleSessions)

    vehicle_sessions_all = query.all()
    vehicle_sessions_all = (
        [new_data.to_dict() for new_data in vehicle_sessions_all]
        if vehicle_sessions_all
        else vehicle_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_all": vehicle_sessions_all},
    }
    return res


async def get_vehicle_sessions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.VehicleSessions)
    query = query.filter(and_(models.VehicleSessions.id == id))

    vehicle_sessions_one = query.first()

    vehicle_sessions_one = (
        (
            vehicle_sessions_one.to_dict()
            if hasattr(vehicle_sessions_one, "to_dict")
            else vars(vehicle_sessions_one)
        )
        if vehicle_sessions_one
        else vehicle_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_one": vehicle_sessions_one},
    }
    return res


async def post_vehicle_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostVehicleSessions,
):
    id: Union[int, float] = raw_data.id
    slot_id: Union[int, float] = raw_data.slot_id
    plate_number: str = raw_data.plate_number
    check_in_dt: str = convert_to_datetime(raw_data.check_in_dt)
    check_out_dt: str = convert_to_datetime(raw_data.check_out_dt)
    total_fee: float = raw_data.total_fee
    payment_status: str = raw_data.payment_status
    session_type: str = raw_data.session_type
    reservation_id: Union[int, float] = raw_data.reservation_id
    attendant_user_id: Union[int, float] = raw_data.attendant_user_id

    record_to_be_added = {
        "id": id,
        "slot_id": slot_id,
        "total_fee": total_fee,
        "check_in_dt": check_in_dt,
        "check_out_dt": check_out_dt,
        "plate_number": plate_number,
        "session_type": session_type,
        "payment_status": payment_status,
        "reservation_id": reservation_id,
        "attendant_user_id": attendant_user_id,
    }
    new_vehicle_sessions = models.VehicleSessions(**record_to_be_added)
    db.add(new_vehicle_sessions)
    db.commit()
    db.refresh(new_vehicle_sessions)
    vehicle_sessions_inserted_record = new_vehicle_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_inserted_record": vehicle_sessions_inserted_record},
    }
    return res


async def put_vehicle_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVehicleSessionsId,
):
    id: Union[int, float] = raw_data.id
    slot_id: Union[int, float] = raw_data.slot_id
    plate_number: str = raw_data.plate_number
    check_in_dt: str = convert_to_datetime(raw_data.check_in_dt)
    check_out_dt: str = convert_to_datetime(raw_data.check_out_dt)
    total_fee: float = raw_data.total_fee
    payment_status: str = raw_data.payment_status
    session_type: str = raw_data.session_type
    reservation_id: Union[int, float] = raw_data.reservation_id
    attendant_user_id: Union[int, float] = raw_data.attendant_user_id

    query = db.query(models.VehicleSessions)
    query = query.filter(and_(models.VehicleSessions.id == id))
    vehicle_sessions_edited_record = query.first()

    if vehicle_sessions_edited_record:
        for key, value in {
            "id": id,
            "slot_id": slot_id,
            "total_fee": total_fee,
            "check_in_dt": check_in_dt,
            "check_out_dt": check_out_dt,
            "plate_number": plate_number,
            "session_type": session_type,
            "payment_status": payment_status,
            "reservation_id": reservation_id,
            "attendant_user_id": attendant_user_id,
        }.items():
            setattr(vehicle_sessions_edited_record, key, value)

        db.commit()

        db.refresh(vehicle_sessions_edited_record)

        vehicle_sessions_edited_record = (
            vehicle_sessions_edited_record.to_dict()
            if hasattr(vehicle_sessions_edited_record, "to_dict")
            else vars(vehicle_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_edited_record": vehicle_sessions_edited_record},
    }
    return res


async def delete_pricing_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PricingRules)
    query = query.filter(and_(models.PricingRules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pricing_rules_deleted = record_to_delete.to_dict()
    else:
        pricing_rules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pricing_rules_deleted": pricing_rules_deleted},
    }
    return res


async def delete_vehicle_sessions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.VehicleSessions)
    query = query.filter(and_(models.VehicleSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicle_sessions_deleted = record_to_delete.to_dict()
    else:
        vehicle_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_deleted": vehicle_sessions_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """X9mQu1M0RjcUtABr19tZTKsu3DyuSEPo9GUWK8R6yAY="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    record_to_be_added = {"email": user_identity, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """X9mQu1M0RjcUtABr19tZTKsu3DyuSEPo9GUWK8R6yAY="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
