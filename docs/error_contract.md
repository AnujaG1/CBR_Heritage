
# CBR Heritage - API Error Contract

All API errors follow this JSON format.

## Error Response

{
  "error": {
    "code": "NOT_FOUND",
    "message": "Requested resource was not found"
  }
}

## HTTP Status Codes

| Status | Meaning |
|---|---|
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 422 | Validation Error |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

## Common Error Codes

- BAD_REQUEST
- UNAUTHORIZED
- FORBIDDEN
- NOT_FOUND
- VALIDATION_ERROR
- INTERNAL_SERVER_ERROR
- SERVICE_UNAVAILABLE
