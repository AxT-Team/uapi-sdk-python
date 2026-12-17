# GetSayingMoment200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_time** | **str** |  | [optional] 
**item** | [**GetSayingDaily200ResponseItem**](GetSayingDaily200ResponseItem.md) |  | [optional] 
**mode** | **str** |  | [optional] 
**seed** | **str** |  | [optional] 
**time_segment** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_saying_moment200_response import GetSayingMoment200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetSayingMoment200Response from a JSON string
get_saying_moment200_response_instance = GetSayingMoment200Response.from_json(json)
# print the JSON string representation of the object
print(GetSayingMoment200Response.to_json())

# convert the object into a dict
get_saying_moment200_response_dict = get_saying_moment200_response_instance.to_dict()
# create an instance of GetSayingMoment200Response from a dict
get_saying_moment200_response_from_dict = GetSayingMoment200Response.from_dict(get_saying_moment200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


