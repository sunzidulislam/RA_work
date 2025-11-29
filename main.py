import streamlit as st

class CellRenderer:
    def __init__(self, subgrid_size):
        self.i = subgrid_size

    def render_subgrid_cell(self):
        """Return HTML for an i×i sub-grid (for base matrix)."""
        cell_html = "<div style='display:inline-block; margin:4px; background:#2d4059; padding:4px; border:2px solid #ea5455; border-radius:4px;'>"

        for r in range(self.i):
            row_html = "<div style='display:flex;'>"
            for c in range(self.i):
                row_html += (
                    "<div style='width:30px; height:30px; border:1px solid #ffd460; background:#16213e;'></div>"
                )
            row_html += "</div>"
            cell_html += row_html

        cell_html += "</div>"
        return cell_html
    
    def render_expanded_cell(self):
        """Return HTML for a simple expanded cell (no sub-grid)."""
        total_size = self.i * 30 + (self.i - 1)  # Account for borders
        cell_html = (
            f"<div style='display:inline-block; margin:4px; "
            f"width:{total_size}px; height:{total_size}px; "
            f"background:#1a1a1a; border:2px solid #555; border-radius:4px;'>"
            "</div>"
        )
        return cell_html


# --------------------- MATRIX HANDLER ---------------------

class MatrixBuilder:
    def __init__(self):
        self.M = 0
        self.N = 0
        self.L = 0
        self.R = 0
        self.i = 1

    def compute_final_size(self):
        """Return expanded matrix size."""
        return self.M + self.L + self.R, self.N + self.L + self.R
    
    def is_base_cell(self, row, col):
        """Check if a cell is part of the original base matrix."""
        return (self.L <= row < self.L + self.M) and (self.L <= col < self.L + self.N)


# --------------------- STREAMLIT APP ---------------------

class StreamlitApp:
    def __init__(self):
        self.builder = MatrixBuilder()

    def render_matrix(self, rows, cols, i, show_expanded=False):
        """Display a rows × cols matrix where base cells have i×i sub-grids."""
        renderer = CellRenderer(i)

        for r in range(rows):
            cols_stream = st.columns(cols)
            for c in range(cols):
                with cols_stream[c]:
                    if show_expanded and not self.builder.is_base_cell(r, c):
                        # Expanded cell - simple cell without sub-grid
                        st.markdown(renderer.render_expanded_cell(), unsafe_allow_html=True)
                    else:
                        # Base cell - with sub-grid
                        st.markdown(renderer.render_subgrid_cell(), unsafe_allow_html=True)

    def run(self):
        st.set_page_config(layout="wide")
        st.title("🔲 Nested Grid Matrix Builder")

        # ----------- STEP 1: Matrix dimensions -----------
        st.subheader("📐 Step 1: Enter Matrix Dimensions")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            self.builder.M = st.number_input("Rows (M)", min_value=1, value=4)
        with col2:
            self.builder.N = st.number_input("Cols (N)", min_value=1, value=4)
        with col3:
            self.builder.i = st.number_input("Sub-grid size (i)", min_value=1, value=2)

        if st.button("Show Base Matrix", type="primary"):
            st.divider()
            st.subheader(f"✨ Base Matrix ({self.builder.M} × {self.builder.N})")
            st.info(f"Each cell contains a {self.builder.i}×{self.builder.i} sub-grid")
            self.render_matrix(self.builder.M, self.builder.N, self.builder.i)

        # ----------- STEP 2: Expand Matrix -----------
        st.divider()
        st.subheader("📏 Step 2: Expand Matrix")
        
        col1, col2 = st.columns(2)
        with col1:
            self.builder.L = st.number_input("L (rows/cols before)", min_value=0, value=1)
        with col2:
            self.builder.R = st.number_input("R (rows/cols after)", min_value=0, value=1)

        if st.button("Show Expanded Matrix", type="primary"):
            rows, cols = self.builder.compute_final_size()
            st.divider()
            st.subheader(f"🎯 Expanded Matrix ({rows} × {cols})")
            
            # Legend
            st.markdown("""
            <div style='background:#0e1117; padding:15px; border-radius:8px; margin-bottom:20px;'>
                <div style='display:flex; gap:30px; align-items:center;'>
                    <div style='display:flex; align-items:center; gap:10px;'>
                        <div style='width:30px; height:30px; background:#2d4059; border:2px solid #ea5455; border-radius:4px;'></div>
                        <span><strong>Base Matrix Cells</strong> (with sub-grids)</span>
                    </div>
                    <div style='display:flex; align-items:center; gap:10px;'>
                        <div style='width:30px; height:30px; background:#1a1a1a; border:2px solid #555; border-radius:4px;'></div>
                        <span><strong>Expanded Cells</strong> (no sub-grids)</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.caption(f"✅ Added {self.builder.L} rows/cols before and {self.builder.R} rows/cols after")
            st.caption(f"✅ Original {self.builder.M}×{self.builder.N} base matrix preserved with {self.builder.i}×{self.builder.i} sub-grids")
            
            self.render_matrix(rows, cols, self.builder.i, show_expanded=True)


# --------------------- RUN APP ---------------------
if __name__ == "__main__":
    app = StreamlitApp()
    app.run()