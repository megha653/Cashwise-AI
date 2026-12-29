
import re


def clean_question(question):
    return str(question).split("\n\n", 1)[0].strip()


def money(value):
    return f"INR {float(value):,.2f}"


def route_fact(question, metrics):

    q = clean_question(question).lower()
    q = re.sub(r"[?!.]", "", q).strip()

    # Route only simple factual questions.
    # Complex questions remain with the LLM.

    patterns = [
        (
            r"(what is|tell me|show me) (the |my )?"
            r"(minimum|lowest) (projected )?cash balance "
            r"(in|under) (the )?stress scenario",
            "worst_minimum_cash",
            "The minimum cash balance in the stress scenario",
            "P04"
        ),
        (
            r"(what is|tell me|show me) (the |my )?"
            r"(lowest|minimum) projected cash( balance)?",
            "minimum_cash",
            "The lowest cash balance in the selected forecast",
            "P04"
        ),
        (
            r"(what is|tell me|show me) (my |the )?"
            r"planned purchase( amount)?",
            "purchase_amount",
            "Your planned purchase amount",
            "P05"
        ),
        (
            r"(what is|tell me|show me) (the |my )?"
            r"(required )?minimum cash buffer",
            "reserve",
            "The required minimum cash buffer",
            "P01"
        ),
        (
            r"(what is|tell me|show me) (the |my )?"
            r"projected closing cash on day (one|1)",
            "day_one_cash",
            "The projected closing cash on day one",
            "P04"
        ),
        (
            r"(what is|tell me|show me) (the |my )?"
            r"(30-day )?ending cash( balance)?",
            "ending_cash",
            "The projected ending cash balance",
            "P04"
        )
    ]

    for pattern, field, label, policy in patterns:

        if re.fullmatch(pattern, q):

            value = metrics.get(field)

            if value is None:
                return None

            return {
                "field": field,
                "value": value,
                "answer": (
                    f"{label} is {money(value)}. "
                    f"This value comes directly from "
                    f"the calculated scenario. [{policy}]"
                ),
                "policy": policy
            }

    if re.fullmatch(
        r"what is (the |my )?first negative cash date"
        r"(,? if any)?",
        q
    ):

        date = metrics.get("first_negative_date")

        answer = (
            f"The first negative cash date is {date}. [P04]"
            if date
            else
            "No negative closing cash balance is "
            "forecast in the selected scenario. [P04]"
        )

        return {
            "field": "first_negative_date",
            "value": date,
            "answer": answer,
            "policy": "P04"
        }

    if re.fullmatch(
        r"what is (the |my )?(current )?"
        r"commercial card marketing decision",
        q
    ):

        return {
            "field": "decision",
            "value": metrics["decision"],
            "answer": (
                f"The current commercial card marketing "
                f"decision is {metrics['decision']}. "
                f"{metrics.get('reason', '')} "
                f"No automatic credit approval is made. "
                f"[P01] [P02]"
            ),
            "policy": "P02"
        }

    return None
