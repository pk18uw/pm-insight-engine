import streamlit as st
import anthropic
import json
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Competitive Intelligence Dashboard",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stApp {
        max-width: 1400px;
        margin: 0 auto;
    }
    .competitor-card {
        background-color: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 20px;
        border-left: 4px solid #1f77b4;
    }
    .section-header {
        color: #1f77b4;
        font-size: 28px;
        font-weight: bold;
        margin-top: 30px;
        margin-bottom: 20px;
        border-bottom: 3px solid #1f77b4;
        padding-bottom: 10px;
    }
    .subsection-header {
        color: #2c3e50;
        font-size: 20px;
        font-weight: bold;
        margin-top: 15px;
        margin-bottom: 10px;
    }
    .strength {
        color: #27ae60;
        font-weight: 500;
    }
    .weakness {
        color: #e74c3c;
        font-weight: 500;
    }
    .opportunity {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
    .question {
        background-color: #e7f3ff;
        border-left: 4px solid #2196F3;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🎯 PM Insight Engine")
    st.markdown("### *Competitive Intelligence at Your Fingertips*")
    st.markdown("---")
    st.markdown("""
    **How it works:**
    1. Enter a product category or company name
    2. Get AI-powered competitive analysis
    3. Review market opportunities
    4. Download insights for your team

    **Powered by Claude 4.6**
    """)
    st.markdown("---")
    st.markdown("*Built for Product Managers*")

# Main content
st.title("Competitive Intelligence Dashboard")
st.markdown("### Discover market opportunities and competitive positioning")

# Input section
product_input = st.text_input(
    "Enter a product category or company name:",
    placeholder="e.g., Project Management Software, Slack, Electric Vehicles, etc.",
    help="Enter any product category or company you want to analyze"
)

analyze_button = st.button("🔍 Generate Analysis", type="primary", use_container_width=True)

def generate_analysis(product_name):
    """Call Claude API to generate competitive analysis"""
    try:
        # Get API key fromsecrets
        api_key = st.secrets["ANTHROPIC_API_KEY"]
        client = anthropic.Anthropic(api_key=api_key)

        # Prompt for structured analysis
        prompt = f"""You are an expert product strategist and competitive intelligence analyst. Analyze the competitive landscape for: {product_name}

Provide a comprehensive competitive analysis in the following JSON structure:

{{
    "market_overview": {{
        "summary": "2-3 paragraph overview of the market landscape, trends, and dynamics",
        "market_size": "Estimated market size and growth",
        "key_trends": ["trend1", "trend2", "trend3"]
    }},
    "competitors": [
        {{
            "name": "Competitor Name",
            "positioning": "One sentence positioning statement",
            "strengths": ["strength1", "strength2", "strength3"],
            "weaknesses": ["weakness1", "weakness2", "weakness3"],
            "target_customer": "Description of primary target customer"
        }}
    ],
    "whitespace_opportunities": [
        {{
            "title": "Opportunity Title",
            "description": "Detailed description of the market gap",
            "potential_impact": "High/Medium/Low and why"
        }}
    ],
    "differentiation_strategy": {{
        "recommended_approach": "Overall strategic recommendation",
        "key_pillars": ["pillar1", "pillar2", "pillar3"],
        "implementation_priorities": ["priority1", "priority2", "priority3"]
    }},
    "pm_questions": [
        {{
            "question": "Key strategic question",
            "context": "Why this question matters"
        }}
    ]
}}

Provide exactly 4 competitors, 3 whitespace opportunities, and 5 key questions. Be specific and actionable. Return ONLY valid JSON, no other text."""

        with st.spinner("🤖 Analyzing competitive landscape..."):
            message = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=4096,
                temperature=0.7,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            # Extract and parse JSON response
            response_text = message.content[0].text

            # Try to find JSON in the response
            if "```json" in response_text:
                json_start = response_text.find("```json") + 7
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()
            elif "```" in response_text:
                json_start = response_text.find("```") + 3
                json_end = response_text.find("```", json_start)
                response_text = response_text[json_start:json_end].strip()

            analysis = json.loads(response_text)
            return analysis

    except Exception as e:
        st.error(f"Error generating analysis: {str(e)}")
        return None

def display_analysis(analysis, product_name):
    """Display the competitive analysis in a formatted dashboard"""

    # Section 1: Market Landscape Overview
    st.markdown('<div class="section-header">📊 Market Landscape Overview</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(analysis["market_overview"]["summary"])
    with col2:
        st.info(f"**Market Size:** {analysis['market_overview']['market_size']}")

    st.markdown("**Key Trends:**")
    for trend in analysis["market_overview"]["key_trends"]:
        st.markdown(f"• {trend}")

    # Section 2: Top 4 Competitors
    st.markdown('<div class="section-header">🏢 Competitive Analysis</div>', unsafe_allow_html=True)

    # Display competitors in 2x2 grid
    row1_col1, row1_col2 = st.columns(2)
    row2_col1, row2_col2 = st.columns(2)

    cols = [row1_col1, row1_col2, row2_col1, row2_col2]

    for idx, competitor in enumerate(analysis["competitors"][:4]):
        with cols[idx]:
            st.markdown(f"""
            <div class="competitor-card">
                <h3 style="color: #1f77b4; margin-top: 0;">{competitor['name']}</h3>
                <p style="font-style: italic; color: #555; margin-bottom: 15px;">"{competitor['positioning']}"</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("**💪 Strengths:**")
            for strength in competitor["strengths"]:
                st.markdown(f'<span class="strength">✓ {strength}</span>', unsafe_allow_html=True)

            st.markdown("**⚠️ Weaknesses:**")
            for weakness in competitor["weaknesses"]:
                st.markdown(f'<span class="weakness">✗ {weakness}</span>', unsafe_allow_html=True)

            st.markdown(f"**🎯 Target Customer:**")
            st.markdown(f"*{competitor['target_customer']}*")
            st.markdown("---")

    # Section 3: Whitespace Opportunities
    st.markdown('<div class="section-header">💡 Whitespace Opportunities</div>', unsafe_allow_html=True)

    for idx, opportunity in enumerate(analysis["whitespace_opportunities"], 1):
        st.markdown(f"""
        <div class="opportunity">
            <h4 style="margin-top: 0; color: #f57c00;">Opportunity {idx}: {opportunity['title']}</h4>
            <p>{opportunity['description']}</p>
            <p><strong>Potential Impact:</strong> {opportunity['potential_impact']}</p>
        </div>
        """, unsafe_allow_html=True)

    # Section 4: Differentiation Strategy
    st.markdown('<div class="section-header">🎯 Recommended Differentiation Strategy</div>', unsafe_allow_html=True)

    st.markdown(f"**Strategic Approach:**")
    st.info(analysis["differentiation_strategy"]["recommended_approach"])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Key Strategic Pillars:**")
        for pillar in analysis["differentiation_strategy"]["key_pillars"]:
            st.markdown(f"• {pillar}")

    with col2:
        st.markdown("**Implementation Priorities:**")
        for priority in analysis["differentiation_strategy"]["implementation_priorities"]:
            st.markdown(f"• {priority}")

    # Section 5: Key Questions
    st.markdown('<div class="section-header">❓ Key Questions a PM Should Be Asking</div>', unsafe_allow_html=True)

    for idx, item in enumerate(analysis["pm_questions"], 1):
        st.markdown(f"""
        <div class="question">
            <h4 style="margin-top: 0; color: #1976d2;">{idx}. {item['question']}</h4>
            <p style="margin-bottom: 0;"><em>{item['context']}</em></p>
        </div>
        """, unsafe_allow_html=True)

def export_analysis_text(analysis, product_name):
    """Convert analysis to downloadable text format"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    text = f"""
COMPETITIVE INTELLIGENCE ANALYSIS
Product/Category: {product_name}
Generated: {timestamp}
{'='*80}

MARKET LANDSCAPE OVERVIEW
{'='*80}
{analysis['market_overview']['summary']}

Market Size: {analysis['market_overview']['market_size']}

Key Trends:
{chr(10).join(f"• {trend}" for trend in analysis['market_overview']['key_trends'])}

{'='*80}
COMPETITIVE ANALYSIS
{'='*80}
"""

    for idx, comp in enumerate(analysis['competitors'], 1):
        text += f"""
{idx}. {comp['name']}
{'-'*40}
Positioning: {comp['positioning']}

Strengths:
{chr(10).join(f"  ✓ {s}" for s in comp['strengths'])}

Weaknesses:
{chr(10).join(f"  ✗ {w}" for w in comp['weaknesses'])}

Target Customer: {comp['target_customer']}

"""

    text += f"""
{'='*80}
WHITESPACE OPPORTUNITIES
{'='*80}
"""

    for idx, opp in enumerate(analysis['whitespace_opportunities'], 1):
        text += f"""
{idx}. {opp['title']}
{'-'*40}
{opp['description']}
Potential Impact: {opp['potential_impact']}

"""

    text += f"""
{'='*80}
RECOMMENDED DIFFERENTIATION STRATEGY
{'='*80}
{analysis['differentiation_strategy']['recommended_approach']}

Key Strategic Pillars:
{chr(10).join(f"• {p}" for p in analysis['differentiation_strategy']['key_pillars'])}

Implementation Priorities:
{chr(10).join(f"• {p}" for p in analysis['differentiation_strategy']['implementation_priorities'])}

{'='*80}
KEY QUESTIONS FOR PRODUCT MANAGERS
{'='*80}
"""

    for idx, q in enumerate(analysis['pm_questions'], 1):
        text += f"""
{idx}. {q['question']}
   {q['context']}

"""

    return text

# Main logic
if analyze_button and product_input:
    analysis = generate_analysis(product_input)

    if analysis:
        # Store in session state for persistence
        st.session_state['analysis'] = analysis
        st.session_state['product_name'] = product_input

# Display analysis if available
if 'analysis' in st.session_state:
    display_analysis(st.session_state['analysis'], st.session_state['product_name'])

    # Download button
    st.markdown("---")
    export_text = export_analysis_text(st.session_state['analysis'], st.session_state['product_name'])

    st.download_button(
        label="📥 Download Analysis as Text File",
        data=export_text,
        file_name=f"competitive_analysis_{st.session_state['product_name'].replace(' ', '_').lower()}_{datetime.now().strftime('%Y%m%d')}.txt",
        mime="text/plain",
        type="secondary",
        use_container_width=True
    )

elif analyze_button and not product_input:
    st.warning("⚠️ Please enter a product category or company name to analyze.")
