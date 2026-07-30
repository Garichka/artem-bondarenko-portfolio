import json
from django.shortcuts import render
from core.data import PROFILE_DATA


def index(request):
    context = {
        "profile": PROFILE_DATA,
        "i18n_json": json.dumps(PROFILE_DATA["i18n"]),
    }
    return render(request, "core/index.html", context)
