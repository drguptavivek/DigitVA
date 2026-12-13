"""JSON error reply shared by the admin panel route modules."""

from flask import jsonify


def _json_error(message, status_code):
    return jsonify({"error": message}), status_code


def _json_dict(req):
    """Return ``(payload_dict, None)`` or ``(None, 400_response)`` when JSON is non-object."""
    raw = req.get_json(silent=True)
    if raw is None:
        return {}, None
    if not isinstance(raw, dict):
        return None, _json_error("A JSON object body is required.", 400)
    return raw, None
