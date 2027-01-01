import pandas as pd
import streamlit as st

from app.graph.support_graph import support_graph
from app.evaluation.triage_evaluator import evaluate_triage
from app.database.ticket_store import load_tickets


st.set_page_config(
    page_title="AI Support Operations Copilot",
    page_icon="🎧",
    layout="wide",
)


# ==================================================
# SESSION STATE
# ==================================================

if "result" not in st.session_state:
    st.session_state.result = None

if "approval_status" not in st.session_state:
    st.session_state.approval_status = None

if "evaluation_result" not in st.session_state:
    st.session_state.evaluation_result = None

if "selected_ticket_id" not in st.session_state:
    st.session_state.selected_ticket_id = None


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.title("🎧 Support Ops")

    st.markdown(
        """
        **AI Support Operations Copilot**

        Core workflow:

        - 🧠 Triage Agent
        - ⏱️ SLA Engine
        - 🔎 Investigation Agent
        - 📚 Knowledge Retrieval
        - 🛠️ Resolution Agent
        - 🚨 Escalation Engine
        - 👤 Human Approval
        - 🧪 Evaluation Framework
        """
    )

    st.divider()

    page = st.radio(
        "Workspace",
        options=[
            "📥 Ticket Analysis",
            "🧪 Agent Evaluation",
        ],
    )

    st.divider()

    if st.session_state.result:

        final_status = (
            st.session_state.result.get(
                "final_status",
                "-"
            )
        )

        st.subheader("Current Status")

        if final_status == "incident_escalation":
            st.error("🚨 Incident Escalation")

        elif final_status == "human_review":
            st.warning("👤 Human Review")

        elif final_status == "auto_safe":
            st.success("✅ Auto Safe")

        else:
            st.info(final_status)

    st.divider()

    if st.button(
        "🗑️ Clear Session",
        width="stretch",
    ):

        st.session_state.result = None
        st.session_state.approval_status = None
        st.session_state.evaluation_result = None
        st.session_state.selected_ticket_id = None

        st.rerun()


# ==================================================
# HEADER
# ==================================================

st.title("🎧 AI Support Operations Copilot")

st.markdown(
    """
    Enterprise-style AI support workflow for
    **ticket triage, SLA assignment, investigation,
    knowledge retrieval, resolution planning,
    escalation, human approval, and model evaluation**.
    """
)

st.divider()


# ==================================================
# PAGE: TICKET ANALYSIS
# ==================================================

if page == "📥 Ticket Analysis":

    st.header("📨 Support Ticket")

    tickets = load_tickets()

    ticket_options = {
        (
            f"{ticket['ticket_id']} — "
            f"{ticket['subject']}"
        ): ticket
        for ticket in tickets
    }

    selected_label = st.selectbox(
        "Select an existing support ticket",
        options=[
            "Custom Ticket",
            *ticket_options.keys(),
        ],
    )

    selected_ticket = None

    if selected_label != "Custom Ticket":

        selected_ticket = ticket_options[
            selected_label
        ]

        st.session_state.selected_ticket_id = (
            selected_ticket["ticket_id"]
        )

    else:

        st.session_state.selected_ticket_id = None


    # ==================================================
    # INPUT VALUES
    # ==================================================

    if selected_ticket:

        customer_id = selected_ticket[
            "customer_id"
        ]

        ticket_text_default = (
            selected_ticket[
                "description"
            ]
        )

        subject = selected_ticket[
            "subject"
        ]

        st.caption(
            f"Selected ticket: "
            f"{selected_ticket['ticket_id']}"
        )

        st.info(
            f"**Subject:** {subject}"
        )

    else:

        customer_id = "cust_1001"

        ticket_text_default = (
            "Our production API has been "
            "returning 429 errors since this "
            "morning. Thousands of customer "
            "requests are failing and our "
            "service is effectively down. "
            "We need help immediately."
        )


    customer_id = st.selectbox(
        "Customer",
        options=[
            "cust_1001",
            "cust_1002",
            "cust_1003",
        ],
        index=[
            "cust_1001",
            "cust_1002",
            "cust_1003",
        ].index(customer_id),
    )


    ticket_text = st.text_area(
        "Ticket description",
        value=ticket_text_default,
        height=160,
    )


    analyze_button = st.button(
        "🚀 Analyze Ticket",
        type="primary",
        width="stretch",
    )


    # ==================================================
    # RUN LANGGRAPH WORKFLOW
    # ==================================================

    if analyze_button:

        if not ticket_text.strip():

            st.error(
                "Please enter a support ticket."
            )

        else:

            initial_state = {
                "customer_id": customer_id,
                "ticket_text": ticket_text,

                "triage": {},
                "sla": {},
                "investigation": {},
                "resolution": {},
                "escalation": {},

                "final_status": "started",
            }

            try:

                with st.spinner(
                    "Running AI support operations workflow..."
                ):

                    result = support_graph.invoke(
                        initial_state
                    )

                st.session_state.result = result
                st.session_state.approval_status = None

            except Exception as error:

                st.error(
                    "The support workflow failed."
                )

                with st.expander(
                    "Technical details"
                ):

                    st.code(
                        str(error)
                    )


    # ==================================================
    # DISPLAY RESULT
    # ==================================================

    result = st.session_state.result


    if result:

        triage = result.get(
            "triage",
            {}
        )

        sla = result.get(
            "sla",
            {}
        )

        investigation = result.get(
            "investigation",
            {}
        )

        resolution = result.get(
            "resolution",
            {}
        )

        escalation = result.get(
            "escalation",
            {}
        )


        # ==================================================
        # OPERATIONS OVERVIEW
        # ==================================================

        st.divider()

        st.header(
            "📊 Operations Overview"
        )

        col1, col2, col3, col4 = (
            st.columns(4)
        )

        with col1:

            st.metric(
                "Priority",
                triage.get(
                    "priority",
                    "-"
                ).upper(),
            )

        with col2:

            st.metric(
                "Category",
                triage.get(
                    "category",
                    "-"
                ).upper(),
            )

        with col3:

            st.metric(
                "AI Confidence",
                (
                    f"{triage.get('confidence', 0) * 100:.0f}%"
                ),
            )

        with col4:

            st.metric(
                "Risk Level",
                escalation.get(
                    "risk_level",
                    "-"
                ).upper(),
            )


        # ==================================================
        # TRIAGE
        # ==================================================

        st.divider()

        st.header("🧠 Triage")

        triage_col1, triage_col2 = (
            st.columns(2)
        )

        with triage_col1:

            st.write(
                "**Summary**"
            )

            st.write(
                triage.get(
                    "summary",
                    "-"
                )
            )

            st.write(
                "**Sentiment**"
            )

            st.write(
                triage.get(
                    "sentiment",
                    "-"
                )
            )

        with triage_col2:

            st.write(
                "**Reasoning**"
            )

            st.write(
                triage.get(
                    "reasoning",
                    "-"
                )
            )


        # ==================================================
        # SLA
        # ==================================================

        st.divider()

        st.header(
            "⏱️ SLA & Routing"
        )

        sla1, sla2, sla3 = (
            st.columns(3)
        )

        with sla1:

            st.metric(
                "Response Time",
                (
                    f"{sla.get('response_time_minutes', 0)} min"
                ),
            )

        with sla2:

            st.metric(
                "Resolution Target",
                (
                    f"{sla.get('resolution_target_minutes', 0)} min"
                ),
            )

        with sla3:

            st.metric(
                "Owner Team",
                sla.get(
                    "owner_team",
                    "-"
                ),
            )

        st.info(
            sla.get(
                "action_summary",
                "-"
            )
        )


        # ==================================================
        # INVESTIGATION
        # ==================================================

        st.divider()

        st.header(
            "🔎 Investigation"
        )

        investigation_col1, investigation_col2 = (
            st.columns(2)
        )

        with investigation_col1:

            st.subheader(
                "Probable Cause"
            )

            st.write(
                investigation.get(
                    "probable_cause",
                    "-"
                )
            )

            st.subheader(
                "Customer Impact"
            )

            st.write(
                investigation.get(
                    "customer_impact",
                    "-"
                )
            )

        with investigation_col2:

            st.subheader(
                "Evidence"
            )

            for evidence in (
                investigation.get(
                    "evidence",
                    []
                )
            ):

                st.markdown(
                    f"- {evidence}"
                )

            st.subheader(
                "Investigation Confidence"
            )

            st.metric(
                "Confidence",
                (
                    f"{investigation.get('confidence', 0) * 100:.0f}%"
                ),
            )


        st.subheader(
            "Recommended Action"
        )

        st.write(
            investigation.get(
                "recommended_action",
                "-"
            )
        )


        # ==================================================
        # RESOLUTION
        # ==================================================

        st.divider()

        st.header(
            "🛠️ Resolution Plan"
        )

        st.write(
            resolution.get(
                "resolution_summary",
                "-"
            )
        )


        resolution_col1, resolution_col2 = (
            st.columns(2)
        )

        with resolution_col1:

            st.subheader(
                "Immediate Actions"
            )

            for action in resolution.get(
                "immediate_actions",
                []
            ):

                st.markdown(
                    f"- {action}"
                )

        with resolution_col2:

            st.subheader(
                "Long-Term Actions"
            )

            for action in resolution.get(
                "long_term_actions",
                []
            ):

                st.markdown(
                    f"- {action}"
                )


        # ==================================================
        # CUSTOMER RESPONSE
        # ==================================================

        st.divider()

        st.header(
            "✉️ AI Draft Response"
        )

        customer_response = (
            resolution.get(
                "customer_response",
                ""
            )
        )

        edited_response = st.text_area(
            "Customer response draft",
            value=customer_response,
            height=180,
        )


        # ==================================================
        # KNOWLEDGE BASE
        # ==================================================

        with st.expander(
            "📚 Retrieved Knowledge Articles"
        ):

            articles = (
                resolution.get(
                    "retrieved_articles",
                    []
                )
            )

            if not articles:

                st.info(
                    "No knowledge articles retrieved."
                )

            for article in articles:

                st.markdown(
                    f"### {article['title']}"
                )

                st.caption(
                    f"Article ID: {article['id']} "
                    f"• Retrieval score: "
                    f"{article['retrieval_score']}"
                )

                st.write(
                    article[
                        "content"
                    ]
                )

                st.divider()


        # ==================================================
        # ESCALATION
        # ==================================================

        st.divider()

        st.header(
            "🚨 Escalation Decision"
        )

        decision = escalation.get(
            "decision",
            "-"
        )

        if decision == "incident_escalation":

            st.error(
                "Critical incident — human approval required."
            )

        elif decision == "human_review":

            st.warning(
                "Human review required."
            )

        elif decision == "auto_safe":

            st.success(
                "Ticket is safe for automated handling."
            )


        esc1, esc2, esc3 = (
            st.columns(3)
        )

        with esc1:

            st.metric(
                "Decision",
                decision,
            )

        with esc2:

            st.metric(
                "Escalation Team",
                escalation.get(
                    "escalation_team",
                    "-"
                ),
            )

        with esc3:

            st.metric(
                "Approval Required",
                (
                    "Yes"
                    if escalation.get(
                        "approval_required",
                        False,
                    )
                    else "No"
                ),
            )


        st.subheader(
            "Decision Reasons"
        )

        for reason in escalation.get(
            "reasons",
            []
        ):

            st.markdown(
                f"- {reason}"
            )


        # ==================================================
        # HUMAN-IN-THE-LOOP
        # ==================================================

        if escalation.get(
            "approval_required",
            False,
        ):

            st.divider()

            st.header(
                "👤 Human Approval"
            )

            st.warning(
                "AI automation is paused until "
                "a human reviewer approves the action."
            )

            approve_col, reject_col, escalate_col = (
                st.columns(3)
            )

            with approve_col:

                if st.button(
                    "✅ Approve Response",
                    width="stretch",
                ):

                    st.session_state.approval_status = (
                        "approved"
                    )

            with reject_col:

                if st.button(
                    "❌ Reject AI Recommendation",
                    width="stretch",
                ):

                    st.session_state.approval_status = (
                        "rejected"
                    )

            with escalate_col:

                if st.button(
                    "🚨 Escalate Incident",
                    width="stretch",
                ):

                    st.session_state.approval_status = (
                        "escalated"
                    )


            approval_status = (
                st.session_state.approval_status
            )

            if approval_status == "approved":

                st.success(
                    "Human reviewer approved "
                    "the AI response."
                )

                st.code(
                    edited_response
                )

            elif approval_status == "rejected":

                st.error(
                    "AI recommendation was rejected."
                )

            elif approval_status == "escalated":

                st.error(
                    "Incident was escalated to "
                    f"{escalation.get('escalation_team', 'the escalation team')}."
                )


        # ==================================================
        # EXECUTION DETAILS
        # ==================================================

        st.divider()

        with st.expander(
            "⚙️ Agent Execution Details"
        ):

            st.subheader(
                "Triage Agent"
            )
            st.json(
                triage
            )

            st.subheader(
                "SLA Engine"
            )
            st.json(
                sla
            )

            st.subheader(
                "Investigation Agent"
            )
            st.json(
                investigation
            )

            st.subheader(
                "Resolution Agent"
            )
            st.json(
                resolution
            )

            st.subheader(
                "Escalation Engine"
            )
            st.json(
                escalation
            )


# ==================================================
# PAGE: AGENT EVALUATION
# ==================================================

elif page == "🧪 Agent Evaluation":

    st.header(
        "🧪 Triage Agent Evaluation"
    )

    st.markdown(
        """
        Run the Triage Agent against the included
        labeled support-ticket evaluation set.

        This evaluates **category classification**
        and **priority classification** independently.
        """
    )

    st.warning(
        "The included evaluation dataset contains "
        "only 6 labeled tickets. The scores below "
        "should be interpreted as demo-set results, "
        "not general production accuracy."
    )


    run_evaluation = st.button(
        "▶️ Run Evaluation",
        type="primary",
        width="stretch",
    )


    if run_evaluation:

        try:

            with st.spinner(
                "Evaluating Triage Agent..."
            ):

                evaluation = evaluate_triage()

            st.session_state.evaluation_result = (
                evaluation
            )

        except Exception as error:

            st.error(
                "Evaluation failed."
            )

            with st.expander(
                "Technical details"
            ):

                st.code(
                    str(error)
                )


    evaluation = (
        st.session_state.evaluation_result
    )


    if evaluation:

        st.divider()

        st.header(
            "📈 Evaluation Results"
        )


        metric1, metric2, metric3, metric4 = (
            st.columns(4)
        )


        with metric1:

            st.metric(
                "Tickets Evaluated",
                evaluation.get(
                    "total_tickets",
                    0,
                ),
            )


        with metric2:

            st.metric(
                "Category Accuracy",
                (
                    f"{evaluation.get('category_accuracy', 0) * 100:.0f}%"
                ),
            )


        with metric3:

            st.metric(
                "Priority Accuracy",
                (
                    f"{evaluation.get('priority_accuracy', 0) * 100:.0f}%"
                ),
            )


        with metric4:

            st.metric(
                "Overall Accuracy",
                (
                    f"{evaluation.get('overall_accuracy', 0) * 100:.0f}%"
                ),
            )


        # ==================================================
        # BASELINE VS OPTIMIZED
        # ==================================================

        st.divider()

        st.subheader(
            "🔬 Evaluation-Driven Improvement"
        )

        comparison_df = pd.DataFrame(
            [
                {
                    "Version": "Baseline",
                    "Category Accuracy": 1.00,
                    "Priority Accuracy": 0.50,
                    "Overall Accuracy": 0.75,
                },
                {
                    "Version": "Optimized Policy",
                    "Category Accuracy": (
                        evaluation.get(
                            "category_accuracy",
                            0,
                        )
                    ),
                    "Priority Accuracy": (
                        evaluation.get(
                            "priority_accuracy",
                            0,
                        )
                    ),
                    "Overall Accuracy": (
                        evaluation.get(
                            "overall_accuracy",
                            0,
                        )
                    ),
                },
            ]
        )


        display_comparison = (
            comparison_df.copy()
        )

        for column in [
            "Category Accuracy",
            "Priority Accuracy",
            "Overall Accuracy",
        ]:

            display_comparison[column] = (
                display_comparison[column]
                .map(
                    lambda value:
                    f"{value * 100:.0f}%"
                )
            )


        st.dataframe(
            display_comparison,
            width="stretch",
            hide_index=True,
        )


        st.caption(
            "Baseline values reflect the first "
            "evaluation run before priority-policy "
            "prompt optimization."
        )


        # ==================================================
        # PER-TICKET RESULTS
        # ==================================================

        st.divider()

        st.subheader(
            "📋 Per-Ticket Evaluation"
        )

        results_df = pd.DataFrame(
            evaluation.get(
                "results",
                []
            )
        )


        if not results_df.empty:

            results_df[
                "confidence"
            ] = (
                results_df[
                    "confidence"
                ]
                * 100
            ).round(0).astype(int).astype(str) + "%"


            results_df[
                "category_correct"
            ] = results_df[
                "category_correct"
            ].map(
                {
                    True: "✅",
                    False: "❌",
                }
            )


            results_df[
                "priority_correct"
            ] = results_df[
                "priority_correct"
            ].map(
                {
                    True: "✅",
                    False: "❌",
                }
            )


            results_df = results_df.rename(
                columns={
                    "ticket_id":
                        "Ticket",

                    "subject":
                        "Subject",

                    "expected_category":
                        "Expected Category",

                    "predicted_category":
                        "Predicted Category",

                    "category_correct":
                        "Category Correct",

                    "expected_priority":
                        "Expected Priority",

                    "predicted_priority":
                        "Predicted Priority",

                    "priority_correct":
                        "Priority Correct",

                    "confidence":
                        "Confidence",
                }
            )


            st.dataframe(
                results_df,
                width="stretch",
                hide_index=True,
            )


        # ==================================================
        # EVALUATION SUMMARY
        # ==================================================

        st.divider()

        st.subheader(
            "🎯 Evaluation Summary"
        )

        category_accuracy = (
            evaluation.get(
                "category_accuracy",
                0,
            )
        )

        priority_accuracy = (
            evaluation.get(
                "priority_accuracy",
                0,
            )
        )

        if (
            category_accuracy == 1.0
            and priority_accuracy == 1.0
        ):

            st.success(
                "The optimized Triage Agent correctly "
                "classified both category and priority "
                "for all 6 tickets in the included "
                "evaluation set."
            )

        else:

            st.info(
                "The evaluation identified remaining "
                "classification errors that can be used "
                "for further prompt and policy iteration."
            )