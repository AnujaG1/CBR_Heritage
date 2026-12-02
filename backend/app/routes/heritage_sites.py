from flask import Blueprint, jsonify, request

from app.models.heritage_site import HeritageSite

heritage_bp = Blueprint("heritage_sites", __name__)

@heritage_bp.route("/api/heritage-sites", methods=["GET"])
def get_heritage_sites():

    heritage_sites = HeritageSite.query.order_by(
        HeritageSite.created_at.desc()
    ).all()

    results = []

    for site in heritage_sites:
        results.append({
            "id": str(site.id),
            "recognition_id": site.recognition_id,
            "name": site.name,
            "short_description": site.short_description,
            "historical_background": site.historical_background,
            "cultural_significance": site.cultural_significance,
            "architectural_overview": site.architectural_overview,
            "visitor_information": site.visitor_information,
            "city": site.city,
            "country": site.country,
            "latitude": float(site.latitude) if site.latitude is not None else None,
            "longitude": float(site.longitude) if site.longitude is not None else None,
            "address": site.address,
            "created_at": site.created_at.isoformat() if site.created_at else None
        })

    return jsonify({
        "status": "success",
        "count": len(results),
        "data": results
    }), 200


# to retrive the single heritage site by ID
from uuid import UUID
@heritage_bp.route("/api/heritage-sites/<site_id>", methods=["GET"])

def get_heritage_site(site_id):

    try:
        site_uuid = UUID(site_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid heritage site ID"
        }), 400

    site = HeritageSite.query.get(site_uuid)

    if site is None:
        return jsonify({
            "status": "error",
            "message": "Heritage site not found"
        }), 404

    result = {
        "id": str(site.id),
        "recognition_id": site.recognition_id,
        "name": site.name,
        "short_description": site.short_description,
        "historical_background": site.historical_background,
        "cultural_significance": site.cultural_significance,
        "architectural_overview": site.architectural_overview,
        "visitor_information": site.visitor_information,
        "city": site.city,
        "country": site.country,
        "latitude": float(site.latitude) if site.latitude is not None else None,
        "longitude": float(site.longitude) if site.longitude is not None else None,
        "address": site.address,
        "created_at": site.created_at.isoformat() if site.created_at else None
    }

    return jsonify({
        "status": "success",
        "data": result
    }), 200


# For POST Method
from app.extensions import db

@heritage_bp.route("/api/heritage-sites", methods=["POST"])
def create_heritage_site():

    #check whether the request contains json
    if not request.is_json:
        return jsonify({
            "status": "error",
            "message": "Request must contain JSON data"
        }), 415

    data = request.get_json()

    #Validate required fields
    recognition_id = data.get("recognition_id")
    name = data.get("name")

    if not isinstance(recognition_id, str) or not recognition_id.strip():
        return jsonify({
            "status": "error",
            "message": "Recognition ID is required"
        }), 400

    if not isinstance(name, str) or not name.strip():
        return jsonify({
            "status": "error",
            "message": "Heritage site name is required."
        }), 400

    recognition_id = recognition_id.strip()
    name = name.strip()

    #Checking for duplicate recognition ID
    existing_site = HeritageSite.query.filter_by(
        recognition_id=recognition_id
    ).first()

    if existing_site:
        return jsonify({
            "status": "error",
            "message": "Recognition ID already exists"
        }), 409

    #validate coordinate
    try:
        latitude = data.get("latitude")
        longitude = data.get("longitude")

        if latitude is not None:
            latitude = float(latitude)
            if not -90 <= latitude <= 90:
                raise ValueError()

        if longitude is not None:
            longitude = float(longitude)
            if not -90 <= longitude <= 90:
                raise ValueError()

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Invalid Latitude or Longitude"
        }), 400

    #Create heritage site object
    site = HeritageSite(
        recognition_id=recognition_id,
        name=name,
        short_description=data.get("short_description"),
        historical_background=data.get("historical_background"),
        cultural_significance=data.get("cultural_significance"),
        architectural_overview=data.get("architectural_overview"),
        visitor_information=data.get("visitor_information"),
        city=data.get("city"),
        country=data.get("country"),
        latitude=latitude,
        longitude=longitude,
        address=data.get("address")
    )

    try:
        db.session.add(site)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to create heritage site"
        }), 500

    # Return newly created heritage site
    return jsonify({
        "status": "success",
        "message": "Heritage site created successfully",
        "data": {
            "id": str(site.id),
            "recognition_id": site.recognition_id,
            "name": site.name,
            "short_description": site.short_description,
            "historical_background": site.historical_background,
            "cultural_significance": site.cultural_significance,
            "architectural_overview": site.architectural_overview,
            "visitor_information": site.visitor_information,
            "city": site.city,
            "country": site.country,
            "latitude": float(site.latitude) if site.latitude is not None else None,
            "longitude": float(site.longitude) if site.longitude is not None else None,
            "address": site.address,
            "created_at": site.created_at.isoformat() if site.created_at else None
        }
    }), 201

