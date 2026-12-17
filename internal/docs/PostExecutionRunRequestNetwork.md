# PostExecutionRunRequestNetwork

沙盒的网络访问策略。未提供时默认采用 offline 断网模式。

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allow_hosts** | **List[str]** | public 模式下允许访问的主机列表（限纯域名或IP）。最多 16 项。 | [optional] 
**allow_ports** | **List[int]** | public 模式下允许访问的目标端口。未提供时默认为 80 和 443。 | [optional] 
**mode** | **str** | offline: 完全断网；public: 受控公网访问；internal: 自由访问网络。 | [optional] 

## Example

```python
from uapi.models.post_execution_run_request_network import PostExecutionRunRequestNetwork

# TODO update the JSON string below
json = "{}"
# create an instance of PostExecutionRunRequestNetwork from a JSON string
post_execution_run_request_network_instance = PostExecutionRunRequestNetwork.from_json(json)
# print the JSON string representation of the object
print(PostExecutionRunRequestNetwork.to_json())

# convert the object into a dict
post_execution_run_request_network_dict = post_execution_run_request_network_instance.to_dict()
# create an instance of PostExecutionRunRequestNetwork from a dict
post_execution_run_request_network_from_dict = PostExecutionRunRequestNetwork.from_dict(post_execution_run_request_network_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


