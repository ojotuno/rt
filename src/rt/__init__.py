"""RT - Recipe Tool: pack, install and automate projects with plain-text recipes."""

try:
    from .buildnum import num as BUILD
except ImportError:  # not generated (running from a source checkout without build.sh)
    BUILD = "dev"

# rt -update: the rt.rt of the newest GitHub release (GitHub redirects "latest" to it). A release is published
# by pushing a tag v* (.github/workflows/release.yml).
UPDATE_URL = "https://github.com/ojotuno/rt/releases/latest/download/rt.rt"
