document.addEventListener('DOMContentLoaded', function() {
    const ctx = document.getElementById('weeklyHoursChart').getContext('2d');
    
    // Use server-side rendered data or fetch from API
    const weeklyHours = {{ weekly_hours | tojson | safe }};
    
    // Update total hours
    const totalHoursElement = document.getElementById('totalHours');
    totalHoursElement.textContent = {{ total_hours }};

    // Create or update the chart
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: weeklyHours.map(item => item.week),
            datasets: [{
                label: 'Hours Worked',
                data: weeklyHours.map(item => item.hours),
                backgroundColor: 'rgba(75, 192, 192, 0.6)',
                borderColor: 'rgba(75, 192, 192, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: 'Hours'
                    }
                }
            },
            plugins: {
                title: {
                    display: true,
                    text: 'Weekly Hours Worked'
                }
            }
        }
    });

    // Optional: Add a function to refresh the chart
    function refreshDashboard() {
        fetch('/api/weekly-hours')
            .then(response => response.json())
            .then(data => {
                // Update chart data
                chart.data.labels = data.map(item => item.week);
                chart.data.datasets[0].data = data.map(item => item.hours);
                chart.update();

                // Update total hours
                fetch('/api/total-hours')
                    .then(response => response.json())
                    .then(totalData => {
                        totalHoursElement.textContent = totalData.total_hours;
                    });
            });
    }
});
