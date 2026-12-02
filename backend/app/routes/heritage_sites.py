from flask import Blueprint, jsonify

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