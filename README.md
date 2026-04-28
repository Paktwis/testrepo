<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Time Display App</title>
    <style>
        body {
            font-family: sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            margin: 0;
            background-color: #f4f4f9;
        }
        #timeDisplay {
            font-size: 3em;
            margin-bottom: 20px;
            color: #333;
        }
        button {
            padding: 10px 20px;
            font-size: 1.1em;
            cursor: pointer;
            background-color: #5cb85c; /* A color that implies 'success' */
            color: white;
            border: none;
            border-radius: 5px;
            transition: background-color 0.2s;
        }
        button:hover {
            background-color: #4cae4c;
        }
    </style>
</head>
<body>

    <h1>Current Time Viewer</h1>
    <div id="timeDisplay">Click the button to see the time</div>
    <button id="showTimeButton">Show Current Time</button>

    <script>
        document.getElementById('showTimeButton').addEventListener('click', function() {
            const now = new Date();
            // Format options for better readability (e.g., "10:30:45 AM")
            const timeString = now.toLocaleString('en-US', { 
                hour: '2-digit', 
                minute: '2-digit', 
                second: '2-digit',
                hour12: true 
            });
            document.getElementById('timeDisplay').textContent = timeString;
        });
    </script>

</body>
</html>