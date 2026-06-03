


def get_filter_type(intent_name: str):

    if intent_name == "REFUND_POLICY":
        return "refund_policy"

    elif intent_name == "RETURN_POLICY":
        return "return_policy"

    elif intent_name == "REFUND_STATUS":
        return "refund_policy"

    elif intent_name == "ORDER_TRACKING":
        return "faq"

    elif intent_name == "ORDER_CANCEL":
        return "faq"

    elif intent_name == "GENERAL_QUERY":
        return "faq"

    elif intent_name == "SHIPPING_POLICY":
        return "shipping_policy"

    elif intent_name == "DELIVERY_DELAY":
        return "shipping_policy"

    else:
        return None