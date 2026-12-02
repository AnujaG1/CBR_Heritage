
from flask import Blueprint, jsonify, request
from uuid import UUID

from app.models.media_asset import MediaAsset


media_bp = Blueprint("media_assets", __name__)


# GET all media assets
@media_bp.route("/api/media-assets", methods=["GET"])
def get_media_assets():

    media_assets = MediaAsset.query.order_by(
        MediaAsset.created_at.desc()
    ).all()

    results = []

    for media in media_assets:
        results.append({
            "id": str(media.id),
            "heritage_site_id": str(media.heritage_site_id) if media.heritage_site_id else None,
            "street_artwork_id": str(media.street_artwork_id) if media.street_artwork_id else None,
            "media_type": media.media_type,
            "media_category": media.media_category,
            "s3_key": media.s3_key,
            "caption": media.caption,
            "credit": media.credit,
            "created_at": media.created_at.isoformat() if media.created_at else None
        })

    return jsonify({
        "status": "success",
        "count": len(results),
        "data": results
    }), 200


# GET a single media asset by ID
@media_bp.route("/api/media-assets/<media_id>", methods=["GET"])
def get_media_asset(media_id):

    try:
        media_uuid = UUID(media_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid media asset ID"
        }), 400

    media = MediaAsset.query.get(media_uuid)

    if media is None:
        return jsonify({
            "status": "error",
            "message": "Media asset not found"
        }), 404

    result = {
        "id": str(media.id),
        "heritage_site_id": str(media.heritage_site_id) if media.heritage_site_id else None,
        "street_artwork_id": str(media.street_artwork_id) if media.street_artwork_id else None,
        "media_type": media.media_type,
        "media_category": media.media_category,
        "s3_key": media.s3_key,
        "caption": media.caption,
        "credit": media.credit,
        "created_at": media.created_at.isoformat() if media.created_at else None
    }

    return jsonify({
        "status": "success",
        "data": result
    }), 200
