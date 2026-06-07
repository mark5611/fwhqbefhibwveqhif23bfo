import requests
def test_downloadSummaryPageExists():
    req = requests.get("https://download.geofabrik.de/europe/")
    assert req.status_code == 200
#