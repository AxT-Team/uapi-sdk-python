# GetSayingRecommend200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**item** | [**GetSayingDaily200ResponseItem**](GetSayingDaily200ResponseItem.md) |  | [optional] 
**mode** | **str** |  | [optional] 
**scene** | [**GetSayingRecommend200ResponseScene**](GetSayingRecommend200ResponseScene.md) |  | [optional] 
**seed** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_saying_recommend200_response import GetSayingRecommend200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetSayingRecommend200Response from a JSON string
get_saying_recommend200_response_instance = GetSayingRecommend200Response.from_json(json)
# print the JSON string representation of the object
print(GetSayingRecommend200Response.to_json())

# convert the object into a dict
get_saying_recommend200_response_dict = get_saying_recommend200_response_instance.to_dict()
# create an instance of GetSayingRecommend200Response from a dict
get_saying_recommend200_response_from_dict = GetSayingRecommend200Response.from_dict(get_saying_recommend200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


