# PostExecutionRun200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cached** | **bool** | 是否命中执行缓存（当前总是为 false）。 | [optional] 
**compile_ms** | **int** | 编译耗时（毫秒）。解释型语言通常为 0。 | [optional] 
**error** | **str** | 环境层面的简短错误原因。无额外错误时为 null。 | [optional] 
**exit_code** | **int** | 进程退出码。若进程未正常产生退出码则返回 null。 | [optional] 
**language** | **str** | 执行环境实际使用的语言名称。 | [optional] 
**run_ms** | **int** | 用户程序实际运行的耗时（毫秒）。 | [optional] 
**security_mode** | **str** | 执行环境的安全策略说明，主要用于诊断回溯。 | [optional] 
**signal** | **int** | 导致进程终止的信号编号（非信号终止时为 null）。 | [optional] 
**status** | **str** | 用户程序的最终状态。 | [optional] 
**stderr** | **str** | 程序的标准错误或编译器诊断信息。 | [optional] 
**stderr_truncated** | **bool** | 标准错误是否因为超出限制被截断。 | [optional] 
**stdout** | **str** | 程序的标准输出。 | [optional] 
**stdout_truncated** | **bool** | 标准输出是否因为超出限制被截断。 | [optional] 
**timed_out** | **bool** | 是否因超过 timeout_ms 限制被终止。 | [optional] 
**total_ms** | **int** | 执行环境内部调度的总耗时（毫秒）。 | [optional] 

## Example

```python
from uapi.models.post_execution_run200_response import PostExecutionRun200Response

# TODO update the JSON string below
json = "{}"
# create an instance of PostExecutionRun200Response from a JSON string
post_execution_run200_response_instance = PostExecutionRun200Response.from_json(json)
# print the JSON string representation of the object
print(PostExecutionRun200Response.to_json())

# convert the object into a dict
post_execution_run200_response_dict = post_execution_run200_response_instance.to_dict()
# create an instance of PostExecutionRun200Response from a dict
post_execution_run200_response_from_dict = PostExecutionRun200Response.from_dict(post_execution_run200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


