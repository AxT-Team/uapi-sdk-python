# uapi.AIModelsApi

All URIs are relative to *https://uapis.cn*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_ai_models**](AIModelsApi.md#get_ai_models) | **GET** /ai/models | 查询 AI 模型列表


# **get_ai_models**
> GetAiModels200Response get_ai_models(q=q, provider=provider, type=type, modality=modality, capability=capability, sort=sort, order=order, page=page, limit=limit)

查询 AI 模型列表

想要在你的 AI 应用里做一个动态的“模型选择器”？或者想对比一下市面上各类大模型的参数和计费价格？这个接口帮你一网打尽全网主流的 AI 模型信息。

## 功能概述
调用此接口，即可获取全网主流 AI 模型的详细名录。不仅包含模型的 ID、名称和所属厂商，还详细标注了该模型支持的输入/输出模态（文本、图像、文件等）以及进阶能力（如深度推理 Reasoning、工具调用 Tools）。

**多维度的筛选与排序**
你可以通过参数对庞大的模型库进行精准过滤。例如，只筛选 `deepseek` 厂商的模型，或者只看支持 `image` 视觉模态的模型；同时还支持按模型发布时间或上下文窗口大小进行排序。

**分页与数量控制**
如果需要完整拉取，可以直接将 `limit` 设为 `0`（默认值）。若仅作展示测试，推荐设定合理的 `limit` 数值。

### Example


```python
import uapi
from uapi.models.get_ai_models200_response import GetAiModels200Response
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
    api_instance = uapi.AIModelsApi(api_client)
    q = 'q_example' # str | 全局模糊搜索关键词，支持匹配模型 ID、名称、厂商或模型描述。 (optional)
    provider = 'deepseek' # str | 按模型所属厂商过滤。支持逗号分隔多选，例如 `deepseek,openai`。查看[全部支持厂商](#enum-list)。 (optional)
    type = 'type_example' # str | 按模型的基础用途类型过滤。 (optional)
    modality = 'modality_example' # str | 按模型支持的模态过滤。只要模型的输入或输出支持该模态即算命中。 (optional)
    capability = 'capability_example' # str | 按模型支持的进阶功能能力过滤。 (optional)
    sort = 'sort_example' # str | 排序字段。不传则使用系统默认排序。 (optional)
    order = 'order_example' # str | 排序方向。 (optional)
    page = 1 # int | 当前请求的页码。默认为 1。 (optional) (default to 1)
    limit = 0 # int | 单次返回的最大数量。范围 0 - 5000。默认值为 0，表示不做分页限制，直接返回全部。 (optional) (default to 0)

    try:
        # 查询 AI 模型列表
        api_response = api_instance.get_ai_models(q=q, provider=provider, type=type, modality=modality, capability=capability, sort=sort, order=order, page=page, limit=limit)
        print("The response of AIModelsApi->get_ai_models:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AIModelsApi->get_ai_models: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **q** | **str**| 全局模糊搜索关键词，支持匹配模型 ID、名称、厂商或模型描述。 | [optional] 
 **provider** | **str**| 按模型所属厂商过滤。支持逗号分隔多选，例如 &#x60;deepseek,openai&#x60;。查看[全部支持厂商](#enum-list)。 | [optional] 
 **type** | **str**| 按模型的基础用途类型过滤。 | [optional] 
 **modality** | **str**| 按模型支持的模态过滤。只要模型的输入或输出支持该模态即算命中。 | [optional] 
 **capability** | **str**| 按模型支持的进阶功能能力过滤。 | [optional] 
 **sort** | **str**| 排序字段。不传则使用系统默认排序。 | [optional] 
 **order** | **str**| 排序方向。 | [optional] 
 **page** | **int**| 当前请求的页码。默认为 1。 | [optional] [default to 1]
 **limit** | **int**| 单次返回的最大数量。范围 0 - 5000。默认值为 0，表示不做分页限制，直接返回全部。 | [optional] [default to 0]

### Return type

[**GetAiModels200Response**](GetAiModels200Response.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | 查询成功，返回符合条件的模型列表及分页元数据。 |  -  |
**400** | 查询参数不合法。例如给定的 limit 超出范围，或传入了不支持的模态/排序类型。 |  -  |
**502** | 模型目录服务暂时不可用，请稍后重试。 |  -  |
**504** | 模型目录加载超时，系统在处理海量模型数据时耗时过长，请稍后重试。 |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

