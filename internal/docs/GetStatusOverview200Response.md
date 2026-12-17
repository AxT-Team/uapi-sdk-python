# GetStatusOverview200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_categories** | **List[object]** |  | [optional] 
**history** | **List[object]** |  | [optional] 
**last_update** | **str** | 最近更新时间 | [optional] 
**services** | **List[object]** |  | [optional] 
**status** | **str** | 整体健康状态 | [optional] 
**uptime** | **object** |  | [optional] 

## Example

```python
from uapi.models.get_status_overview200_response import GetStatusOverview200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetStatusOverview200Response from a JSON string
get_status_overview200_response_instance = GetStatusOverview200Response.from_json(json)
# print the JSON string representation of the object
print(GetStatusOverview200Response.to_json())

# convert the object into a dict
get_status_overview200_response_dict = get_status_overview200_response_instance.to_dict()
# create an instance of GetStatusOverview200Response from a dict
get_status_overview200_response_from_dict = GetStatusOverview200Response.from_dict(get_status_overview200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


