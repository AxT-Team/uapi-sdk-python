# PostExecutionRun400Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from uapi.models.post_execution_run400_response import PostExecutionRun400Response

# TODO update the JSON string below
json = "{}"
# create an instance of PostExecutionRun400Response from a JSON string
post_execution_run400_response_instance = PostExecutionRun400Response.from_json(json)
# print the JSON string representation of the object
print(PostExecutionRun400Response.to_json())

# convert the object into a dict
post_execution_run400_response_dict = post_execution_run400_response_instance.to_dict()
# create an instance of PostExecutionRun400Response from a dict
post_execution_run400_response_from_dict = PostExecutionRun400Response.from_dict(post_execution_run400_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


