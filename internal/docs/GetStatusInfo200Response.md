# GetStatusInfo200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**go_version** | **str** | Go 运行时版本 | [optional] 
**platform** | **str** | 运行平台 | [optional] 
**version** | **str** | 应用版本号 | [optional] 

## Example

```python
from uapi.models.get_status_info200_response import GetStatusInfo200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetStatusInfo200Response from a JSON string
get_status_info200_response_instance = GetStatusInfo200Response.from_json(json)
# print the JSON string representation of the object
print(GetStatusInfo200Response.to_json())

# convert the object into a dict
get_status_info200_response_dict = get_status_info200_response_instance.to_dict()
# create an instance of GetStatusInfo200Response from a dict
get_status_info200_response_from_dict = GetStatusInfo200Response.from_dict(get_status_info200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


