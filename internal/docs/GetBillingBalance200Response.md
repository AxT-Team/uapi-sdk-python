# GetBillingBalance200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_id** | **int** |  | [optional] 
**active_quota_buckets** | **int** |  | [optional] 
**authenticated** | **bool** |  | [optional] 
**balance** | **int** |  | [optional] 
**balance_fallback** | **bool** |  | [optional] 
**balance_limit** | **int** |  | [optional] 
**balance_remaining** | **int** |  | [optional] 
**credits_limit** | **int** |  | [optional] 
**credits_remaining** | **int** |  | [optional] 
**credits_used** | **int** |  | [optional] 
**currency** | **str** |  | [optional] 
**default_stop_on_empty** | **bool** |  | [optional] 
**limits** | [**List[GetBillingBalance200ResponseLimitsInner]**](GetBillingBalance200ResponseLimitsInner.md) |  | [optional] 
**quota_buckets** | [**List[GetBillingBalance200ResponseQuotaBucketsInner]**](GetBillingBalance200ResponseQuotaBucketsInner.md) |  | [optional] 
**quota_limit** | **int** |  | [optional] 
**quota_remaining** | **int** |  | [optional] 
**quota_reset_at** | **str** |  | [optional] 
**quota_used** | **int** |  | [optional] 
**quota_window_seconds** | **int** |  | [optional] 
**source** | **str** |  | [optional] 
**unit** | **str** |  | [optional] 
**visitor_quota_limit** | **int** |  | [optional] 
**visitor_quota_remaining** | **int** |  | [optional] 
**visitor_quota_reset_at** | **str** |  | [optional] 
**visitor_quota_used** | **int** |  | [optional] 

## Example

```python
from uapi.models.get_billing_balance200_response import GetBillingBalance200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetBillingBalance200Response from a JSON string
get_billing_balance200_response_instance = GetBillingBalance200Response.from_json(json)
# print the JSON string representation of the object
print(GetBillingBalance200Response.to_json())

# convert the object into a dict
get_billing_balance200_response_dict = get_billing_balance200_response_instance.to_dict()
# create an instance of GetBillingBalance200Response from a dict
get_billing_balance200_response_from_dict = GetBillingBalance200Response.from_dict(get_billing_balance200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


