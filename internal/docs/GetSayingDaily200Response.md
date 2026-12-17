# GetSayingDaily200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** |  | [optional] 
**item** | [**GetSayingDaily200ResponseItem**](GetSayingDaily200ResponseItem.md) |  | [optional] 
**mode** | **str** |  | [optional] 
**seed** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_saying_daily200_response import GetSayingDaily200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetSayingDaily200Response from a JSON string
get_saying_daily200_response_instance = GetSayingDaily200Response.from_json(json)
# print the JSON string representation of the object
print(GetSayingDaily200Response.to_json())

# convert the object into a dict
get_saying_daily200_response_dict = get_saying_daily200_response_instance.to_dict()
# create an instance of GetSayingDaily200Response from a dict
get_saying_daily200_response_from_dict = GetSayingDaily200Response.from_dict(get_saying_daily200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


