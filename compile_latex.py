import subprocess

def tex_to_pdf(tex_file):
    try:
        # Run pdflatex twice to resolve references (e.g., TOC, citations)
        subprocess.run(
            ['pdflatex', '-interaction=nonstopmode', tex_file],
            check=True,
            stdout=subprocess.PIPE,  # Suppress output (optional)
            stderr=subprocess.PIPE
        )
        print(f"✅ PDF generated: {tex_file.replace('.tex', '.pdf')}")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e.stderr.decode()}")

# Example usage
tex_to_pdf("test.tex")  # Replace with your .tex filename