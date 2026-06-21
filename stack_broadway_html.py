"""
Broadway Group - Batch Action History Stack
Generates an HTML report that you can open in any browser.
No internet connection needed after generation.
"""

class BatchActionStack:
    """Stack implementation for tracking Broadway Group warehouse actions."""
    
    def __init__(self, capacity=1000):
        self.capacity = capacity
        self.actions = []
        self.top = -1
    
    def is_empty(self):
        return self.top == -1
    
    def is_full(self):
        return self.top == self.capacity - 1
    
    def push(self, action):
        if self.is_full():
            return f"ERROR: Stack is full - cannot record '{action}'"
        self.actions.append(action)
        self.top += 1
        return f"SUCCESS: '{action}' recorded (Position: {self.top})"
    
    def pop(self):
        if self.is_empty():
            return "ERROR: No actions to undo - history is empty"
        removed_action = self.actions.pop()
        self.top -= 1
        return f"UNDONE: '{removed_action}' removed from history"
    
    def peek(self):
        if self.is_empty():
            return "No recent actions to display"
        return f"Most recent action: '{self.actions[self.top]}'"
    
    def get_history_html(self):
        """Return HTML-formatted history display"""
        if self.is_empty():
            return "<p style='color:#888;'>No actions in history</p>"
        
        html = f"""
            <p><strong>Total actions:</strong> {self.top + 1}</p>
            <hr>
        """
        for i in range(len(self.actions)):
            position = "TOP" if i == self.top else str(i)
            html += f"<p>[{position}] {self.actions[i]}</p>"
        
        return html


def generate_html_report():
    """Run the Broadway scenario and generate a complete HTML report"""
    
    history = BatchActionStack(100)
    outputs = []
    
    # ============================================
    # SCENARIO 1: Production Manager adds batches
    # ============================================
    outputs.append("<h3>SCENARIO 1: Production Manager adds new batches</h3>")
    outputs.append(history.push("Added batch B-1001 (Brown Bread, Expires: 2026-03-15)"))
    outputs.append(history.push("Added batch B-1002 (White Bread, Expires: 2026-03-12)"))
    outputs.append(history.push("Added batch B-1003 (Brown Bread, Expires: 2026-03-18)"))
    outputs.append(history.push("Added batch B-1004 (Flour, Expires: 2026-04-01)"))
    
    # ============================================
    # SCENARIO 2: Warehouse Supervisor dispatches
    # ============================================
    outputs.append("<h3>SCENARIO 2: Warehouse Supervisor dispatches batches</h3>")
    outputs.append(history.push("Dispatched batch B-1002 to Supermarket X"))
    outputs.append(history.push("Dispatched batch B-1001 to Supermarket Y"))
    
    # ============================================
    # SCENARIO 3: View most recent action (Peek)
    # ============================================
    outputs.append("<h3>SCENARIO 3: Check most recent action</h3>")
    outputs.append(history.peek())
    
    # ============================================
    # SCENARIO 4: Mistake detected - Undo
    # ============================================
    outputs.append("<h3>SCENARIO 4: Mistake detected - wrong batch dispatched!</h3>")
    outputs.append("Supervisor realizes B-1001 was actually out of stock...")
    outputs.append(history.pop())
    
    # ============================================
    # SCENARIO 5: Quality Control - contamination
    # ============================================
    outputs.append("<h3>SCENARIO 5: Quality Control finds contamination</h3>")
    outputs.append("Batch B-1004 has contamination - must be removed!")
    outputs.append(history.pop())
    
    # ============================================
    # SCENARIO 6: Final status
    # ============================================
    outputs.append("<h3>SCENARIO 6: Final inventory state</h3>")
    outputs.append("System ready for next shift.")
    
    # ============================================
    # Build the complete HTML page
    # ============================================
    
    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Broadway Group - Stack Implementation</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 950px;
            margin: 40px auto;
            padding: 25px;
            background: #f0f4f8;
            color: #1a1a2e;
        }}
        h1 {{
            color: #0d47a1;
            border-bottom: 3px solid #0d47a1;
            padding-bottom: 10px;
        }}
        .subtitle {{
            color: #555;
            font-size: 0.9em;
            margin-top: -10px;
            margin-bottom: 25px;
        }}
        .card {{
            background: white;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        .card h2 {{
            margin-top: 0;
            color: #0d47a1;
        }}
        .card h3 {{
            margin-top: 0;
            color: #0d47a1;
            font-size: 1em;
            border-left: 4px solid #0d47a1;
            padding-left: 10px;
        }}
        .output-item {{
            padding: 5px 0;
            border-bottom: 1px solid #eee;
        }}
        .output-item:last-child {{
            border-bottom: none;
        }}
        .success {{ color: #2e7d32; }}
        .error {{ color: #c62828; }}
        .undo {{ color: #e65100; }}
        .history-box {{
            background: #f5f5f5;
            padding: 15px;
            border-radius: 5px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
        }}
        .footer {{
            text-align: center;
            color: #888;
            font-size: 0.85em;
            margin-top: 25px;
            border-top: 1px solid #ddd;
            padding-top: 15px;
        }}
        .info-bar {{
            background: #e3f2fd;
            padding: 12px 18px;
            border-radius: 6px;
            margin-bottom: 20px;
        }}
        .info-bar strong {{
            color: #0d47a1;
        }}
        .tag {{
            display: inline-block;
            background: #0d47a1;
            color: white;
            padding: 2px 12px;
            border-radius: 12px;
            font-size: 0.75em;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 0.95em;
        }}
        th {{
            background: #e3f2fd;
            padding: 10px;
            border: 1px solid #ddd;
            text-align: left;
        }}
        td {{
            padding: 10px;
            border: 1px solid #ddd;
            text-align: left;
        }}
        .center {{
            text-align: center;
        }}
        .highlight {{
            background: #f9f9f9;
        }}
        .sub-header {{
            font-size: 0.85em;
            color: #555;
            margin-bottom: 5px;
        }}
    </style>
</head>
<body>

    <h1>🏭 Broadway Group</h1>
    <p class="subtitle">Batch Action History System — Stack Data Structure Implementation</p>

    <div class="info-bar">
        <strong>Group:</strong> Broadways Millers &nbsp;|&nbsp;
        <strong>Course:</strong> BIT 4105 — Advanced Data Structures &nbsp;|&nbsp;
        <strong>Member:</strong> Emmanueli Muriuki &nbsp;|&nbsp;
        <strong>Structure:</strong> Stack <span class="tag">LIFO</span>
    </div>

    <hr>

    <!-- Execution Log -->
    <div class="card">
        <h2>📋 Execution Log</h2>
'''
    
    # Add each output item with appropriate styling
    for item in outputs:
        if "<h3>" in item:
            html_content += item
        elif "SUCCESS" in item:
            html_content += f'<div class="output-item success">✅ {item}</div>'
        elif "ERROR" in item:
            html_content += f'<div class="output-item error">❌ {item}</div>'
        elif "UNDONE" in item:
            html_content += f'<div class="output-item undo">↩️ {item}</div>'
        else:
            html_content += f'<div class="output-item">{item}</div>'
    
    html_content += f'''
    </div>

    <!-- Current History -->
    <div class="card">
        <h2>📚 Current Batch History</h2>
        <div class="history-box">
            {history.get_history_html()}
        </div>
    </div>

    <!-- Final History -->
    <div class="card">
        <h2>✅ Final Batch History</h2>
        <div class="history-box">
            {history.get_history_html()}
        </div>
    </div>

    <!-- Complexity Summary -->
    <div class="card">
        <h2>📊 Complexity Analysis</h2>
        <table>
            <tr>
                <th>Operation</th>
                <th class="center">Time Complexity</th>
                <th class="center">Space Complexity</th>
                <th>Description</th>
            </tr>
            <tr>
                <td><strong>Push</strong> (Add Action)</td>
                <td class="center">O(1)</td>
                <td class="center">O(1)</td>
                <td>Adds action to the top of stack</td>
            </tr>
            <tr class="highlight">
                <td><strong>Pop</strong> (Undo Action)</td>
                <td class="center">O(1)</td>
                <td class="center">O(1)</td>
                <td>Removes the most recent action</td>
            </tr>
            <tr>
                <td><strong>Peek</strong> (View Recent)</td>
                <td class="center">O(1)</td>
                <td class="center">O(1)</td>
                <td>Views top action without removing</td>
            </tr>
            <tr class="highlight">
                <td><strong>Search</strong> (Find Action)</td>
                <td class="center">O(n)</td>
                <td class="center">O(1)</td>
                <td>May need to traverse entire stack</td>
            </tr>
            <tr>
                <td><strong>Storage</strong> (n Actions)</td>
                <td class="center">-</td>
                <td class="center">O(n)</td>
                <td>Memory grows linearly with actions</td>
            </tr>
        </table>
        <p style="font-size:0.85em; color:#555; margin-top:12px;">
            <strong>Note:</strong> O(1) = constant time, O(n) = linear time (slower as data grows)
        </p>
    </div>

    <!-- Key Observations -->
    <div class="card">
        <h2>💡 Key Observations</h2>
        <ul style="line-height:1.8;">
            <li><strong>Stack excels at:</strong> Undo/rollback operations (O(1) push and pop)</li>
            <li><strong>Stack limitation:</strong> Cannot search for a specific batch by ID (O(n))</li>
            <li><strong>Best used as:</strong> Supporting structure for action history</li>
            <li><strong>For Broadway:</strong> Stack allows supervisors to quickly undo mistakes</li>
        </ul>
    </div>

    <div class="footer">
        <p>Broadway Group — Thika, Kenya | Stack Implementation &copy; 2026</p>
        <p style="font-size:0.8em; color:#aaa;">Generated from Python code — No internet connection required</p>
    </div>

</body>
</html>
'''
    
    # Write the HTML file
    with open("stack_report.html", "w", encoding="utf-8") as file:
        file.write(html_content)
    
    print("=" * 60)
    print("  ✅ HTML REPORT GENERATED SUCCESSFULLY!")
    print("=" * 60)
    print("")
    print("  📁 File saved as: stack_report.html")
    print("  📂 Location: " + __import__('os').getcwd())
    print("")
    print("  🌐 Next step: Double-click the file to open in your browser.")
    print("  📸 Then take screenshots for your GitHub repository.")
    print("=" * 60)


# Run the generator
if __name__ == "__main__":
    generate_html_report()