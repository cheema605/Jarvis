from workflow_calls import *

def call_corresponding_func(functions):
    if not isinstance(functions, list):
        print("Invalid function list.")
        return
    workflow_returns = []

    for item in functions:
        function_name = item.get("function")
        params = item.get("params", {})

        if function_name in globals():
            try:
                func = globals()[function_name]
                result = func(**params)
                print(f"\n✅ Function `{function_name}` executed successfully. Result: {result}")
                workflow_returns.append(f"{function_name}->{result['status']}")
            except Exception as e:
                print(f"\n❌ Error executing `{function_name}`: {e}")
        else:
            print(f"\n⚠️ Function `{function_name}` not found in imported workflows.")
            workflow_returns.append(f"{function_name}->Not found or available in system")

    return workflow_returns
