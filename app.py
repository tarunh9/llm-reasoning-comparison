"""
Reasoning Methods Comparison Tool
Compare CoT, ToT, GoT, and AoT approaches
"""

import streamlit as st
import asyncio
from typing import Optional, Dict, Any
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Reasoning Methods Comparison",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for dark theme and styling
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #f1f5f9 !important;
    }
    
    /* Cards and containers */
    .stExpander {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 8px;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 24px;
        color: #22c55e;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
    }
    
    /* Success/Info boxes */
    .stSuccess, .stInfo {
        background-color: #1e293b;
        border-radius: 8px;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #334155;
        border-radius: 8px 8px 0 0;
        color: #94a3b8;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #6366f1;
        color: white;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


def main():
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 style="font-size: 3rem; background: linear-gradient(135deg, #6366f1, #22c55e);
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                   font-weight: 800;">
            Reasoning Methods Comparison
        </h1>
        <p style="color: #94a3b8; font-size: 1.2rem;">
            Compare CoT, ToT, GoT, and AoT reasoning approaches
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for info
    with st.sidebar:
        st.markdown("## Methods")
        st.markdown("""
        **CoT** - Chain of Thoughts
        - Linear step-by-step reasoning
        - Single or iterative passes
        
        **ToT** - Tree of Thoughts
        - Explore multiple paths
        - Evaluate and prune branches
        
        **GoT** - Graph of Thoughts
        - Generate + aggregate solutions
        - Combines multiple perspectives
        
        **AoT** - Atom of Thoughts
        - Markovian decomposition
        - Contract solved sub-problems
        """)
        
        st.markdown("---")
        
        st.markdown("## Metrics")
        st.markdown("""
        - Latency
        - Token usage
        - LLM calls
        - Cost
        - Answer quality
        """)
        
        st.markdown("---")
        
        st.markdown("## Setup")
        
        # API Base URL (pre-configured)
        from src.llm_client import DEFAULT_API_BASE
        st.text_input(
            "API Base URL",
            value=DEFAULT_API_BASE,
            disabled=True,
            help="LiteLLM proxy endpoint"
        )
        
        api_key = st.text_input(
            "API Key (optional)",
            type="password",
            placeholder="Enter your API key if required",
            help="API key for authentication (if required by proxy)"
        )
        
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
            os.environ["ANTHROPIC_API_KEY"] = api_key
            os.environ["GOOGLE_API_KEY"] = api_key
            st.success("API key set!")
    
    # Import components
    from components.input_panel import render_input_panel
    from components.metrics_panel import render_metrics_panel, render_multi_method_comparison
    from components.reasoning_viz import render_reasoning_visualization, render_multi_method_viz
    from src.llm_client import LLMClient
    from src.cot_engine import CoTEngine
    from src.tot_engine import ToTEngine
    from src.got_engine import GoTEngine
    from src.aot_engine import AoTEngine
    from src.metrics import ComparisonMetrics, Metrics
    
    # Main content area
    tab1, tab2, tab3 = st.tabs(["Run Comparison", "Results", "Documentation"])
    
    with tab1:
        # Input panel
        input_data = render_input_panel()
        
        if input_data:
            st.markdown("---")
            st.markdown("### Running Comparison...")
            
            # Initialize LLM client
            llm_client = LLMClient(
                model=input_data["model"],
                temperature=input_data["temperature"],
                max_tokens=input_data["max_tokens"],
            )
            
            # Get selected methods
            methods = input_data.get("methods", {"cot": True, "aot": True})
            selected_methods = [k for k, v in methods.items() if v]
            
            if len(selected_methods) < 2:
                st.warning("Please select at least 2 methods to compare.")
            else:
                # Progress indicators
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                try:
                    results: Dict[str, Any] = {}
                    progress_step = 90 // len(selected_methods)
                    current_progress = 0
                    
                    # Run CoT
                    if "cot" in selected_methods:
                        iterative = input_data.get("iterative_cot", True)
                        mode_text = "Iterative CoT" if iterative else "Single-Pass CoT"
                        status_text.text(f"Running {mode_text}...")
                        cot_engine = CoTEngine(llm_client, iterative=iterative)
                        results["cot"] = cot_engine.solve(input_data["problem"])
                        current_progress += progress_step
                        progress_bar.progress(current_progress)
                    
                    # Run ToT
                    if "tot" in selected_methods:
                        status_text.text("Running Tree of Thoughts...")
                        tot_engine = ToTEngine(llm_client, num_thoughts=3, max_depth=2)
                        results["tot"] = tot_engine.solve(input_data["problem"])
                        current_progress += progress_step
                        progress_bar.progress(current_progress)
                    
                    # Run GoT
                    if "got" in selected_methods:
                        status_text.text("Running Graph of Thoughts...")
                        got_engine = GoTEngine(llm_client, num_initial=3, aggregation_rounds=1)
                        results["got"] = got_engine.solve(input_data["problem"])
                        current_progress += progress_step
                        progress_bar.progress(current_progress)
                    
                    # Run AoT
                    if "aot" in selected_methods:
                        status_text.text("Running Atom of Thoughts...")
                        aot_engine = AoTEngine(llm_client, parallel=input_data["parallel_atoms"])
                        results["aot"] = aot_engine.solve(input_data["problem"])
                        current_progress += progress_step
                        progress_bar.progress(current_progress)
                    
                    progress_bar.progress(100)
                    status_text.text("Complete!")
                    
                    # Store results
                    st.session_state["results"] = results
                    st.session_state["problem"] = input_data["problem"]
                    st.session_state["expected_answer"] = input_data.get("expected_answer")
                    
                    st.success(f"Comparison complete! Ran {len(results)} methods.")
                    
                    # Show quick summary
                    st.markdown("### Quick Summary")
                    render_multi_method_comparison(results, key_prefix="tab1_")
                    
                except Exception as e:
                    st.error(f"Error running comparison: {str(e)}")
                    st.exception(e)
    
    with tab2:
        if "results" in st.session_state:
            results = st.session_state["results"]
            problem = st.session_state.get("problem", "")
            expected = st.session_state.get("expected_answer")
            
            # Full metrics panel
            render_multi_method_comparison(results, key_prefix="tab2_")
            
            st.markdown("---")
            
            # Reasoning visualization
            render_multi_method_viz(results)
            
            # Show answers
            st.markdown("---")
            st.markdown("### Answers by Method")
            
            cols = st.columns(len(results))
            method_names = {"cot": "Chain of Thoughts", "tot": "Tree of Thoughts", 
                          "got": "Graph of Thoughts", "aot": "Atom of Thoughts"}
            
            for i, (method, result) in enumerate(results.items()):
                with cols[i]:
                    st.markdown(f"**{method_names.get(method, method.upper())}**")
                    answer = result.metrics.final_answer if hasattr(result, 'metrics') else result.final_answer
                    st.text_area(f"Answer ({method})", value=answer[:500] if answer else "N/A", 
                                height=200, key=f"answer_{method}", disabled=True)
            
            if expected:
                st.markdown("---")
                st.markdown(f"**Expected Answer:** {expected}")
        else:
            st.info("Run a comparison first to see results here.")
            
            # Show demo mode option
            if st.button("Load Demo Results"):
                # Create demo results
                demo_results = {
                    "cot": type('obj', (object,), {
                        'metrics': Metrics(total_latency=4.2, input_tokens=450, output_tokens=800,
                                          total_tokens=1250, llm_calls=4, estimated_cost=0.045,
                                          reasoning_steps=5, method="cot", model="demo",
                                          final_answer="Demo CoT answer"),
                        'final_answer': "Demo CoT answer"
                    })(),
                    "aot": type('obj', (object,), {
                        'metrics': Metrics(total_latency=2.8, input_tokens=520, output_tokens=370,
                                          total_tokens=890, llm_calls=5, estimated_cost=0.032,
                                          reasoning_steps=7, atom_count=4, method="aot", model="demo",
                                          final_answer="Demo AoT answer"),
                        'final_answer': "Demo AoT answer"
                    })(),
                }
                
                st.session_state["results"] = demo_results
                st.session_state["problem"] = "Demo problem"
                st.rerun()
    
    with tab3:
        st.markdown("""
        ## Documentation
        
        ### Reasoning Methods Overview
        
        This tool compares four advanced reasoning approaches for LLMs:
        
        ---
        
        ### CoT: Chain of Thoughts
        
        Linear, step-by-step reasoning. The model shows its work in a sequential chain.
        
        **Modes:**
        - **Single Pass**: One LLM call (fast, efficient)
        - **Iterative**: Multiple refinement passes (4 calls: initial → refine → refine → verify)
        
        **Best for:** Simple, sequential reasoning problems
        
        **Reference:** [Chain-of-Thought Prompting (Wei et al., 2022)](https://arxiv.org/abs/2201.11903)
        
        ---
        
        ### ToT: Tree of Thoughts
        
        Explores multiple reasoning paths in a tree structure. Generates multiple branches, 
        evaluates each, and prunes low-scoring paths.
        
        **Process:**
        1. Generate N possible next steps
        2. Evaluate each path (score 1-10)
        3. Keep top K paths (beam search)
        4. Repeat for desired depth
        5. Complete solution from best path
        
        **LLM Calls:** ~10 (3 generate × 2 depths + evaluations + final)
        
        **Best for:** Problems with multiple valid approaches
        
        **Reference:** [Tree of Thoughts (Yao et al., 2023)](https://arxiv.org/abs/2305.10601)
        
        ---
        
        ### GoT: Graph of Thoughts
        
        Generates multiple complete solutions, then aggregates the best elements.
        
        **Process:**
        1. Generate N initial solutions
        2. Pairwise aggregate solutions
        3. Refine final solution
        4. Score result
        
        **LLM Calls:** ~6 (1 generate + 2 aggregate + 1 refine + 1 score)
        
        **Best for:** Problems benefiting from diverse perspectives
        
        **Reference:** [Graph of Thoughts (Besta et al., 2023)](https://arxiv.org/abs/2308.09687)
        
        ---
        
        ### AoT: Atom of Thoughts
        
        Markovian decomposition where the problem is progressively simplified 
        by solving atomic sub-problems and contracting them into the main problem.
        
        **Process:**
        1. Decompose into independent sub-problems (atoms)
        2. Solve atoms in single LLM call
        3. Contract: Incorporate solutions into simplified problem
        4. Repeat until atomic (fully solved)
        
        **LLM Calls:** 3-5 (decompose/solve + contract per transition)
        
        **Key Insight:** Each state is self-contained (Markovian), enabling efficient 
        progressive simplification.
        
        **Best for:** Complex, multi-step problems that can be decomposed
        
        **Reference:** [Atom of Thoughts (Teng et al., 2025)](https://arxiv.org/abs/2502.12018)
        
        ---
        
        ### Comparison Table
        
        | Method | LLM Calls | Structure | Parallelization | Strength |
        |--------|-----------|-----------|-----------------|----------|
        | CoT (Single) | 1 | Linear | None | Speed |
        | CoT (Iterative) | 4 | Linear | None | Refinement |
        | ToT | ~10 | Tree | Branch exploration | Multiple paths |
        | GoT | ~6 | Graph | Solution aggregation | Diversity |
        | AoT | 3-5 | DAG | Atom solving | Decomposition |
        
        ### Metrics Explained
        
        - **Latency**: Total wall-clock time
        - **Tokens**: Input + output token count
        - **Cost**: Estimated API cost
        - **LLM Calls**: Number of API requests
        
        ### When to Use Each Method
        
        | Problem Type | Recommended |
        |--------------|-------------|
        | Simple math | CoT (Single) |
        | Essay/creative | CoT (Iterative) |
        | Decision with options | ToT |
        | Brainstorming | GoT |
        | Complex multi-step | AoT |
        """)


if __name__ == "__main__":
    main()

