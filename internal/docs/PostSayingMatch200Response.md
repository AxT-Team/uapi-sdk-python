# PostSayingMatch200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limit** | **int** |  | [optional] 
**mode** | **str** |  | [optional] 
**query** | **str** |  | [optional] 
**results** | [**List[PostSayingMatch200ResponseResultsInner]**](PostSayingMatch200ResponseResultsInner.md) |  | [optional] 
**total** | **int** |  | [optional] 

## Example

```python
from uapi.models.post_saying_match200_response import PostSayingMatch200Response

# TODO update the JSON string below
json = "{}"
# create an instance of PostSayingMatch200Response from a JSON string
post_saying_match200_response_instance = PostSayingMatch200Response.from_json(json)
# print the JSON string representation of the object
print(PostSayingMatch200Response.to_json())

# convert the object into a dict
post_saying_match200_response_dict = post_saying_match200_response_instance.to_dict()
# create an instance of PostSayingMatch200Response from a dict
post_saying_match200_response_from_dict = PostSayingMatch200Response.from_dict(post_saying_match200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


