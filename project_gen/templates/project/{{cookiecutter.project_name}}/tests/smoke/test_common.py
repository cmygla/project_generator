from clients.http.common_service import SearchApi


async def test_common(common_service_search_api: SearchApi):
    response = await common_service_search_api.v1_search_get()
