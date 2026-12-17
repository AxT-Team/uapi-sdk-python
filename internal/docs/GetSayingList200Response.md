# GetSayingList200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**categories** | **List[str]** |  | [optional] 
**corpora** | **List[str]** |  | [optional] 
**tags** | **List[str]** |  | [optional] 

## Example

```python
from uapi.models.get_saying_list200_response import GetSayingList200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetSayingList200Response from a JSON string
get_saying_list200_response_instance = GetSayingList200Response.from_json(json)
# print the JSON string representation of the object
print(GetSayingList200Response.to_json())

# convert the object into a dict
get_saying_list200_response_dict = get_saying_list200_response_instance.to_dict()
# create an instance of GetSayingList200Response from a dict
get_saying_list200_response_from_dict = GetSayingList200Response.from_dict(get_saying_list200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


