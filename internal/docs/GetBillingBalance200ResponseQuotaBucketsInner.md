# GetBillingBalance200ResponseQuotaBucketsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bucket_id** | **int** |  | [optional] 
**consumed_units** | **int** |  | [optional] 
**expired** | **bool** |  | [optional] 
**expires_at** | **str** |  | [optional] 
**initial_units** | **int** |  | [optional] 
**remaining_units** | **int** |  | [optional] 
**resource_code** | **str** |  | [optional] 
**resource_name** | **str** |  | [optional] 

## Example

```python
from uapi.models.get_billing_balance200_response_quota_buckets_inner import GetBillingBalance200ResponseQuotaBucketsInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetBillingBalance200ResponseQuotaBucketsInner from a JSON string
get_billing_balance200_response_quota_buckets_inner_instance = GetBillingBalance200ResponseQuotaBucketsInner.from_json(json)
# print the JSON string representation of the object
print(GetBillingBalance200ResponseQuotaBucketsInner.to_json())

# convert the object into a dict
get_billing_balance200_response_quota_buckets_inner_dict = get_billing_balance200_response_quota_buckets_inner_instance.to_dict()
# create an instance of GetBillingBalance200ResponseQuotaBucketsInner from a dict
get_billing_balance200_response_quota_buckets_inner_from_dict = GetBillingBalance200ResponseQuotaBucketsInner.from_dict(get_billing_balance200_response_quota_buckets_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


