# PostSayingMatch200ResponseResultsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**item** | [**GetSayingDaily200ResponseItem**](GetSayingDaily200ResponseItem.md) |  | [optional] 
**matched_terms** | **List[str]** |  | [optional] 
**score** | **int** |  | [optional] 

## Example

```python
from uapi.models.post_saying_match200_response_results_inner import PostSayingMatch200ResponseResultsInner

# TODO update the JSON string below
json = "{}"
# create an instance of PostSayingMatch200ResponseResultsInner from a JSON string
post_saying_match200_response_results_inner_instance = PostSayingMatch200ResponseResultsInner.from_json(json)
# print the JSON string representation of the object
print(PostSayingMatch200ResponseResultsInner.to_json())

# convert the object into a dict
post_saying_match200_response_results_inner_dict = post_saying_match200_response_results_inner_instance.to_dict()
# create an instance of PostSayingMatch200ResponseResultsInner from a dict
post_saying_match200_response_results_inner_from_dict = PostSayingMatch200ResponseResultsInner.from_dict(post_saying_match200_response_results_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


