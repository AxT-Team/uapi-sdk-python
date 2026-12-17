# uapi.StatusApi

All URIs are relative to *https://uapis.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_status_info**](StatusApi.md#get_status_info) | **GET** /status/info | 获取应用版本信息
[**get_status_overview**](StatusApi.md#get_status_overview) | **GET** /status/overview | 获取公开状态概览
[**get_status_ratelimit**](StatusApi.md#get_status_ratelimit) | **GET** /status/ratelimit | 限流状态
[**get_status_usage**](StatusApi.md#get_status_usage) | **GET** /status/usage | 获取API端点使用统计


# **get_status_info**
> GetStatusInfo200Response get_status_info()

获取应用版本信息

获取 UAPI 后端服务的版本号、Go 版本及运行平台等公开基本信息。

### Example


```python
import uapi
from uapi.models.get_status_info200_response import GetStatusInfo200Response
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
    api_instance = uapi.StatusApi(api_client)

    try:
        # 获取应用版本信息
        api_response = api_instance.get_status_info()
        print("The response of StatusApi->get_status_info:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->get_status_info: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetStatusInfo200Response**](GetStatusInfo200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 成功返回应用信息 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_status_overview**
> GetStatusOverview200Response get_status_overview(days=days)

获取公开状态概览

获取系统整体健康状态、服务状态、接口分类与可用性历史。

### Example


```python
import uapi
from uapi.models.get_status_overview200_response import GetStatusOverview200Response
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
    api_instance = uapi.StatusApi(api_client)
    days = 90 # int | 历史天数（1-90，默认 90）。 (optional) (default to 90)

    try:
        # 获取公开状态概览
        api_response = api_instance.get_status_overview(days=days)
        print("The response of StatusApi->get_status_overview:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->get_status_overview: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **days** | **int**| 历史天数（1-90，默认 90）。 | [optional] [default to 90]

### Return type

[**GetStatusOverview200Response**](GetStatusOverview200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 成功返回公开状态概览 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_status_ratelimit**
> GetStatusRatelimit200Response get_status_ratelimit(authorization)

限流状态

想了解当前服务的运行状态吗？这个接口可以返回关键监控指标。

## 功能概述
此接口用于查看当前服务状态，包括并发请求数、当前限制值、系统负载等信息，适合管理员排查运行情况。

> [!IMPORTANT]
> 此接口为管理接口，需要提供有效的管理员级别API密钥才能访问。

### 认证方式
请在请求头中添加 `Authorization: Bearer <你的API密钥>`。

> 注意：该接口在 `uapipro` 中属于 `ManagementStatus` 权限，仅限管理密钥（`Authorization: Bearer <management_key>`）调用，普通用户 API Key 无法访问。

### Example

* Bearer (JWT) Authentication (BearerAuth):

```python
import uapi
from uapi.models.get_status_ratelimit200_response import GetStatusRatelimit200Response
from uapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://uapis.cn
# See configuration.py for a list of all supported configuration parameters.
configuration = uapi.Configuration(
    host = "https://uapis.cn"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): BearerAuth
configuration = uapi.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with uapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = uapi.StatusApi(api_client)
    authorization = 'Bearer sk-xxx' # str | Bearer类型的API密钥认证头。例如：`Bearer sk-xxx`

    try:
        # 限流状态
        api_response = api_instance.get_status_ratelimit(authorization)
        print("The response of StatusApi->get_status_ratelimit:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->get_status_ratelimit: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **authorization** | **str**| Bearer类型的API密钥认证头。例如：&#x60;Bearer sk-xxx&#x60; | 

### Return type

[**GetStatusRatelimit200Response**](GetStatusRatelimit200Response.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询成功，返回限流器的详细状态数据。 |  -  |
**401** | 未授权 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_status_usage**
> GetStatusUsage200Response get_status_usage(path=path)

获取API端点使用统计

想知道哪个API接口最受欢迎吗？这个接口提供了详细的“账单”。

## 功能概述
此接口用于获取每个API端点（Endpoint）的使用情况统计。你可以查询所有端点的列表，也可以通过 `path` 参数指定查询某一个特定端点。返回信息包括调用次数和平均处理时长

### Example


```python
import uapi
from uapi.models.get_status_usage200_response import GetStatusUsage200Response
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
    api_instance = uapi.StatusApi(api_client)
    path = '/api/v1/image/motou' # str | （可选）如果你想查询某个特定的端点，请提供它的路径，例如 '/api/v1/image/motou'。如果留空，则返回所有端点的统计列表。 (optional)

    try:
        # 获取API端点使用统计
        api_response = api_instance.get_status_usage(path=path)
        print("The response of StatusApi->get_status_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->get_status_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **path** | **str**| （可选）如果你想查询某个特定的端点，请提供它的路径，例如 &#39;/api/v1/image/motou&#39;。如果留空，则返回所有端点的统计列表。 | [optional] 

### Return type

[**GetStatusUsage200Response**](GetStatusUsage200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询某条路径时 |  -  |
**404** | 未找到 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

