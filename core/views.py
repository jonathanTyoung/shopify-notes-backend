import os, requests
from django.http import JsonResponse, HttpResponseRedirect
from urllib.parse import urlencode
from .models import Store
from .shopify_auth import verify_session_token

SHOPIFY_API_KEY = os.getenv("SHOPIFY_API_KEY")
SHOPIFY_API_SECRET = os.getenv("SHOPIFY_API_SECRET")
APP_URL = os.getenv("APP_URL")

def auth_install(request):
    shop = request.GET.get("shop")
    redirect_uri = f"{APP_URL}/auth/callback/"
    scopes = "read_products,write_products"

    url = (
        f"https://{shop}/admin/oauth/authorize?"
        + urlencode({"client_id": SHOPIFY_API_KEY, "scope": scopes, "redirect_uri": redirect_uri})
    )
    return HttpResponseRedirect(url)

def auth_callback(request):
    shop = request.GET.get("shop")
    code = request.GET.get("code")

    token_res = requests.post(
        f"https://{shop}/admin/oauth/access_token",
        json={
            "client_id": SHOPIFY_API_KEY,
            "client_secret": SHOPIFY_API_SECRET,
            "code": code,
        },
    ).json()

    Store.objects.update_or_create(
        shop=shop,
        defaults={"access_token": token_res["access_token"]},
    )

    return HttpResponseRedirect(f"https://admin.shopify.com/store/{shop}/apps")

def hello(request):
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    payload = verify_session_token(token)
    return JsonResponse({"message": f"Hello from {payload['dest']}!"})
