import json
import os
import logging
import cost_explorer, services_inventory, service_actions
logger = logging.getLogger()
logger.setLevel(logging.INFO)
DEFAULT_REGION = os.environ.get("AWS_DEFAULT_REGION", "us-east-1")

def lambda_handler(event, context):
    logger.info(f"Received event: {json.dumps(event)}")
    action = event.get("action")
    region = event.get("region", DEFAULT_REGION)
    params = event.get("params", {})

    try:
        body = json.loads(event.get("body", "{}"))
        if not body and "action" in event:
            body=event
        action=body.get("action")
        region=body.get("region", DEFAULT_REGION)
        logger.info(f"Parsed body action:'{action}', region: {region}")

        if action=="ping":
            import boto3
            sts=boto3.client("sts")
           
            identity=sts.get_caller_identity()
            logger.info(f"Identity got is {identity}")
            
            result = {
                "account_id": identity.get("Account"),
                "arn": identity.get("Arn")
            }
        elif action=="get_cost_summary":
            days=body.get("days",30)
            result = cost_explorer.get_cost_breakdown(days=days)
        elif action=="get_cost_summaryV2":
            startDate=body.get("startDate","")
            endDate=body.get("endDate","")
            result = cost_explorer.get_cost_breakdownV2(startDate=startDate,endDate=endDate)
        elif action == "get_cost_forecast":
            result = cost_explorer.get_monthly_forecast()
        elif action == "get_all_services":
            result = services_inventory.get_all_services(region=region)
        elif action == "list_ec2":
            result = {"instances" : services_inventory.get_ec2_instances(region=region)}
        elif action == "list_rds":
            result = {"instances" : services_inventory.get_rds_instances(region=region)}
        elif action == "list_s3":
            result = {"buckets": services_inventory.get_s3_buckets()}
        elif action == "list_lambda":
            result = {"functions": services_inventory.get_lambda_functions(region=region)}
        elif action == "list_ecs":
            result = {"clusters": []}
            if hasattr(services_inventory, "get_ecs_clusters"):
                result["clusters"]=services_inventory.get_ecs_clusters(region=region)
        elif action == "list_elasticache":
            result = {"clusters": []}
            if hasattr(services_inventory, "get_elasticache_clusters"):
                result["clusters"]=services_inventory.get_elasticache_clusters(region=region)
        elif action == "get_all_services":
            result = services_inventory.get_all_services()
        elif action == "list_nat_gateways":
            result = {"nat_gateways": []}
            if hasattr(services_inventory, "get_nat_gateways"):
                result["nat_gateways"]=services_inventory.get_nat_gateways(region=region)
        elif action == "stop_ec2":
            instance_ids=body.get("instance_ids",[])
            results=[]
            for iid in instance_ids:
                results.append(service_actions.stop_ec2(instance_id=iid,region=region))
            result={"results": results}
        elif action == "start_ec2":
            instance_ids=body.get("instance_ids",[])
            results=[]
            for iid in instance_ids:
                results.append(service_actions.start_ec2(instance_id=iid,region=region))
            result={"results": results}
        elif action == "terminate_ec2":
            instance_ids=body.get("instance_ids",[])
            results=[]
            for iid in instance_ids:
                results.append(service_actions.terminate_ec2(instance_id=iid,region=region))
            result={"results": results}
        elif action == "start_rds":
            db_ids=body.get("db_identifiers",[])
            results=[]
            for iid in db_ids:
                results.append(service_actions.start_rds(db_identifier=iid,region=region))
            result={"results": results}
        elif action == "stop_rds":
            db_ids=body.get("db_identifiers",[])
            results=[]
            for iid in db_ids:
                results.append(service_actions.stop_rds(db_identifier=iid,region=region))
            result={"results": results}
        elif action == "delete_s3":
            bucket=body.get("bucket_name","")
            results=service_actions.empty_and_delete_s3_bucket(bucket_name=bucket)
            result={"results": results}
        elif action == "delete_lambda":
            functionNames=body.get("function_names",[])
            results=[]
            for funcN in functionNames:
                results.append(service_actions.delete_lambda(function_name=functionNames))
            result={"results": results}
        elif action == "delete_elasticache":
            clusterIds=body.get("cluster_ids",[])
            results=[]
            for id in clusterIds:
                results.append(service_actions.delete_elasticache(cluster_id=id))
            result={"results": results}
        elif action == "delete_nat_gateway":
            natIds=body.get("nat_gateway_ids",[])
            results=[]
            for id in natIds:
                results.append(service_actions.delete_nat_gateway(nat_id=id))
            result={"results": results}
        else:
            return _response(400,{"error": f"Unknown action: {action}"})
        logger.info(f"The result before response that I got is {result}")
        res= _response(200,result)
        logger.info(f"The response that I got is {res}")
        return res
    except Exception as ee:
        logger.error(f"Error handling action: {ee}", exc_info=True)
        return _response(500, {"error": str(ee)})


def _response(status_code: int, body: dict) ->dict:
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps(body)
    }