<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Spam Email Classifier</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        body {
            font-family: 'Inter', sans-serif;
            background-color: #000000;
        }
        #results-list {
            max-height: 400px;
            overflow-y: auto;
            border-radius: 12px;
            border: 2px solid #5d3596;
            padding: 1rem;
        }
        .container-box {
            background-color: #111111;
            border-radius: 20px;
            border: 2px solid #5d3596;
            box-shadow: 0 0 20px #5d3596;
        }
    </style>
</head>
<body class="bg-black min-h-screen flex items-center justify-center p-4">

    <div class="container-box p-8 w-full max-w-2xl">
        <h1 class="text-3xl font-bold text-gray-50 text-center mb-2">
            Spam Email Classifier
        </h1>
        <p class="text-center text-gray-400 mb-8">
            Upload your CSV dataset to classify a list of emails.
        </p>

        <div class="mb-6 bg-gray-900 p-4 rounded-lg border border-dashed border-purple-500">
            <label for="csv-upload" class="block text-gray-200 font-semibold mb-2">Upload your dataset (CSV)</label>
            <input type="file" id="csv-upload" accept=".csv" class="w-full text-sm text-gray-400
                file:mr-4 file:py-2 file:px-4
                file:rounded-full file:border-0
                file:text-sm file:font-semibold
                file:bg-purple-600 file:text-white
                hover:file:bg-purple-700 transition-colors cursor-pointer">
            <div id="upload-status" class="mt-2 text-sm text-gray-400 italic">Please upload a CSV file to begin classification.</div>
        </div>

        <div class="mt-4">
            <p class="text-lg font-bold text-gray-200 mb-2 mt-4">Classification Results</p>
            <div id="results-list" class="space-y-4">
                <div class="p-4 rounded-lg bg-gray-900 text-gray-500 text-center italic">
                    Results will appear here after upload.
                </div>
            </div>
        </div>
    </div>

    <script>
        const spamKeywords = ['free', 'money', 'congratulations', 'win', 'prize', 'urgent', 'claim', 'deal', 'offer', 'now', 'click', 'cash', 'loan', 'credit', 'viagra'];
        const hamKeywords = ['meeting', 'project', 'report', 'attachment', 'team', 'question', 'regarding', 'status', 'hello', 'sent', 'please', 'find', 'minutes', 'schedule', 'document'];

        function classifyEmail(text) {
            const lowerCaseText = text.toLowerCase();
            let spamScore = 0;
            let hamScore = 0;

            const words = lowerCaseText.split(/\s+/);

            words.forEach(word => {
                const cleanedWord = word.replace(/[.,\/#!$%\^&\*;:{}=\-_`~()]/g, "");
                if (spamKeywords.includes(cleanedWord)) {
                    spamScore++;
                }
                if (hamKeywords.includes(cleanedWord)) {
                    hamScore++;
                }
            });

            if (spamScore > hamScore) {
                return "spam";
            }
            return "ham";
        }

        const uploadInput = document.getElementById('csv-upload');
        const uploadStatus = document.getElementById('upload-status');
        const resultsList = document.getElementById('results-list');

        uploadInput.addEventListener('change', (event) => {
            const file = event.target.files[0];
            if (!file) {
                uploadStatus.textContent = "Please upload a CSV file to begin classification.";
                return;
            }

            uploadStatus.textContent = `Processing file: ${file.name}...`;
            resultsList.innerHTML = `<div class="p-4 rounded-lg bg-gray-900 text-gray-500 text-center italic">Classifying emails...</div>`;

            const reader = new FileReader();
            reader.onload = (e) => {
                try {
                    const csvText = e.target.result;
                    const lines = csvText.trim().split('\n').slice(1);
                    resultsList.innerHTML = '';

                    lines.forEach(line => {
                        if (!line.trim()) return;
                        const columns = line.split(',');
                        const actualLabel = columns[0].toLowerCase().trim();
                        const emailContent = columns.slice(1).join(',').trim();
                        
                        const predictedLabel = classifyEmail(emailContent);
                        const isCorrect = predictedLabel === actualLabel;

                        const resultItem = document.createElement('div');
                        resultItem.className = `p-4 rounded-lg border-2 ${isCorrect ? 'bg-green-900 border-green-600' : 'bg-red-900 border-red-600'}`;
                        
                        const truncatedEmail = emailContent.length > 100 ? emailContent.substring(0, 100) + '...' : emailContent;
                        
                        resultItem.innerHTML = `
                            <div class="flex items-center space-x-2 mb-2">
                                <span class="text-sm font-semibold text-gray-400">Actual: ${actualLabel.toUpperCase()}</span>
                            </div>
                            <div class="text-sm text-gray-200 mb-2 italic">"${truncatedEmail}"</div>
                            <div class="flex items-center space-x-2">
                                <span class="font-bold text-gray-200">Prediction:</span>
                                <span class="${predictedLabel === 'spam' ? 'text-red-500' : 'text-green-500'} font-bold">
                                    ${predictedLabel.toUpperCase()}
                                </span>
                                <span class="text-sm text-gray-400">(${isCorrect ? 'Correct' : 'Incorrect'})</span>
                            </div>
                        `;
                        resultsList.appendChild(resultItem);
                    });

                    uploadStatus.textContent = `Classification complete.`;
                } catch (error) {
                    uploadStatus.textContent = "Error: Could not process file. Please ensure it is a valid CSV with 'label' and 'message' columns.";
                    resultsList.innerHTML = `<div class="p-4 rounded-lg bg-red-900 border-red-600 text-red-500 text-center italic">Error processing file.</div>`;
                }
            };
            reader.readAsText(file);
        });
    </script>
</body>
</html>