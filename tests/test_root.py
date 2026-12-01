# Root endpoint returns the API name and docs path without login
def test_root_returns_api_name_and_docs(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "api": "Pharma Invoice Verification API",
        "docs": "/docs",
    }
