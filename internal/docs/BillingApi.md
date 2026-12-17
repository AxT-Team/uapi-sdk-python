# uapi.BillingApi

All URIs are relative to *https://uapis.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_billing_balance**](BillingApi.md#get_billing_balance) | **GET** /billing/balance | 查询账户余额与配额快照


# **get_billing_balance**
> GetBillingBalance200Response get_billing_balance()

查询账户余额与配额快照

使用 API Key 查询当前账户余额、积分与配额桶快照；匿名请求时返回当前访客 IP 的免费月度配额快照。

### Example


```python
import uapi
from uapi.models.get_billing_balance200_response import GetBillingBalance200Response
from uapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://uapis.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = uapi.Configuration(
    host = "https://uapis.cn"
)


# Enter a context with an instance of the API client
with uapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = uapi.BillingApi(api_client)

    try:
        # 查询账户余额与配额快照
        api_response = api_instance.get_billing_balance()
        print("The response of BillingApi->get_billing_balance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BillingApi->get_billing_balance: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetBillingBalance200Response**](GetBillingBalance200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 成功返回余额与配额快照 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

