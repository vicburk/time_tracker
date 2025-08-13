let currentEntryId = null;

document.getElementById('clockInBtn').addEventListener('click', async () => {
    try {
        console.log("Clock In button clicked");  // Debug log
        const response = await fetch('/clock-in', { 
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        console.log("Response status:", response.status);  // Debug log
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.message || 'Clock in failed');
        }
        
        const data = await response.json();
        console.log("Clock in data:", data);  // Debug log
        
        currentEntryId = data.entry_id;
        document.getElementById('clockInBtn').disabled = true;
        document.getElementById('clockOutBtn').disabled = false;
    } catch (error) {
        console.error("Clock in error:", error);
        alert(`Failed to clock in: ${error.message}`);
    }
});

document.getElementById('clockOutBtn').addEventListener('click', async () => {
    if (!currentEntryId) {
        alert("No active clock-in entry");
        return;
    }

    try {
        console.log("Clock Out button clicked");  // Debug log
        const response = await fetch('/clock-out', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ entry_id: currentEntryId })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.message || 'Clock out failed');
        }

        document.getElementById('clockInBtn').disabled = false;
        document.getElementById('clockOutBtn').disabled = true;
        currentEntryId = null;

        // Refresh entries
        await loadEntries();
    } catch (error) {
        console.error("Clock out error:", error);
        alert(`Failed to clock out: ${error.message}`);
    }
});

async function loadEntries() {
    try {
        const response = await fetch('/entries');
        const data = await response.json();
        
        const entriesList = document.getElementById('entriesList');
        entriesList.innerHTML = '';
        
        data.entries.forEach(entry => {
            const li = document.createElement('li');
            
            // Create a more detailed and readable entry
            const clockInText = `Clock In: ${entry[1]}`;
            const clockOutText = `Clock Out: ${entry[2]}`;
            
            li.textContent = `${clockInText} | ${clockOutText}`;
            
            entriesList.appendChild(li);
        });

        // Optionally, trigger dashboard refresh
        // If you have a refreshDashboard function
        // refreshDashboard();
    } catch (error) {
        console.error("Error loading entries:", error);
    }
}

// Load entries on page load
loadEntries();
