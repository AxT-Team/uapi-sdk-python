# PostExecutionRunRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** | 完整的源代码内容。最大 65536 字节。 | 
**language** | **str** | 编程语言及其推荐标识符。 | 
**network** | [**PostExecutionRunRequestNetwork**](PostExecutionRunRequestNetwork.md) |  | [optional] 
**packs** | **List[str]** | 请求加载的第三方库运行包。可选值：python-libs、node-libs（JavaScript/TypeScript 共用）、go-libs、c-libs、cpp-libs。各包包含的库请见[支持的库列表](#enum-list)。不需要时传空数组 [] 或不传。 | [optional] 
**stdin** | **str** | 传递给程序的标准输入流内容。最大 65536 字节。 | [optional] 
**timeout_ms** | **int** | 用户程序的执行超时时间（毫秒）。范围 1 - 30000。 | [optional] 

## Example

```python
from uapi.models.post_execution_run_request import PostExecutionRunRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PostExecutionRunRequest from a JSON string
post_execution_run_request_instance = PostExecutionRunRequest.from_json(json)
# print the JSON string representation of the object
print(PostExecutionRunRequest.to_json())

# convert the object into a dict
post_execution_run_request_dict = post_execution_run_request_instance.to_dict()
# create an instance of PostExecutionRunRequest from a dict
post_execution_run_request_from_dict = PostExecutionRunRequest.from_dict(post_execution_run_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


