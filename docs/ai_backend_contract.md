
# CBR Heritage - AI Recognition Contract

## 1. Recognition Location

Image recognition is performed locally on the Flutter mobile
application using an on-device ML model.

The image is not uploaded to Flask for recognition.

## 2. AI Output Format

The AI model must return the following fields:

- recognition_id: string
- object_type: string
- confidence: number (0 to 1)

## 3. Example: Heritage Site

{
  "recognition_id": "SITE_001",
  "object_type": "heritage_site",
  "confidence": 0.96
}

## 4. Example: Street Artwork

{
  "recognition_id": "ART_001",
  "object_type": "street_artwork",
  "confidence": 0.93
}

## 5. Object Types

| Object Type | Database Table |
|---|---|
| heritage_site | heritage_sites |
| street_artwork | street_artworks |

## 6. Integration Rules

- recognition_id must match a database record.
- object_type determines the backend API endpoint.
- confidence must be between 0 and 1.
- The model does not generate heritage descriptions.
- The backend retrieves official information from PostgreSQL.
- The Flutter application handles unrecognized results.

## 7. Recognition Flow

1. Flutter captures an image.
2. On-device ML model processes the image.
3. Model returns recognition_id, object_type and confidence.
4. Flutter selects the corresponding API endpoint.
5. Flutter attaches the Cognito access token.
6. Backend retrieves the matching record and media.
7. Flutter displays the returned information.
