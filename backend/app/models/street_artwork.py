import uuid

from app.extensions import db

class StreetArtwork(db.Model):

    __tablename__ = "street_artworks"

    id = db.Column(uuid4
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    recognition_id = id.Column(db.String, nullable=False)
    title = db.Column(db.String, nullable=False)

    short_description = db.Column(db.Text)
    artist_name = db.Column(db.String)
    artist_bio = db.Column(db.Text)
    story_behind_artwork = db.Column(db.Text)
    inspiration = db.Column(db.Text)
    intended_message = db.Column(db.Text)
    cultural_context = db.Column(db.Text)

    artist_contact = db.Column(db.JSON)

    city = db.Column(db.String)
    
