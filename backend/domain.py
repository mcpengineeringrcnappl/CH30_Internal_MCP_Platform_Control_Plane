"""Chapter 30 domain computation; owned by this backend."""
import hashlib
import ipaddress
import json
import re
import statistics
import time
from collections import deque
from datetime import datetime, timezone
from urllib.parse import urlsplit
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from jsonschema import Draft202012Validator

def result(summary, facts, allowed=True, patch=None):
    return {'allowed': bool(allowed), 'summary': summary, 'facts': facts, 'proposed_patch': patch or {}}

def evaluate(record, parameters):
    data = record['data']
    approved = data['registration']['approved'] and parameters.get('plane', 'control') == 'control'
    return result('Control-plane registration and policy bundle reviewed; no runtime infrastructure provisioned.', {'registration': data['registration'], 'policy_bundle': data['policy_bundle'], 'tenant': record['workspace'], 'data_plane_write': False, 'failure_isolation': 'Fixed per-chapter database and child session'}, approved, {'registration_state': 'reviewed'})
