document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const searchInput = document.getElementById('search-input');
    const clearSearchBtn = document.getElementById('clear-search-btn');
    const categoryChips = document.querySelectorAll('#category-chips .chip');
    const timelineItems = document.querySelectorAll('.timeline-item');
    const noResultsPanel = document.getElementById('no-results-panel');
    const resetFiltersBtn = document.getElementById('reset-filters-btn');
    const visibleCountEl = document.getElementById('visible-count');
    const timelineLine = document.querySelector('.timeline-line');
    
    let activeCategory = 'all';
    let searchQuery = '';

    // Initialize UI
    filterTalks();
    initCountdown();

    // Search Input Event Listeners
    searchInput.addEventListener('input', (e) => {
        searchQuery = e.target.value.toLowerCase().trim();
        
        // Show/hide clear button
        if (searchQuery.length > 0) {
            clearSearchBtn.style.display = 'block';
        } else {
            clearSearchBtn.style.display = 'none';
        }
        
        filterTalks();
    });

    clearSearchBtn.addEventListener('click', () => {
        searchInput.value = '';
        searchQuery = '';
        clearSearchBtn.style.display = 'none';
        searchInput.focus();
        filterTalks();
    });

    // Category Chip Event Listeners
    categoryChips.forEach(chip => {
        chip.addEventListener('click', () => {
            // Remove active class from all chips
            categoryChips.forEach(c => c.classList.remove('active'));
            // Add active class to clicked chip
            chip.classList.add('active');
            
            activeCategory = chip.getAttribute('data-category');
            filterTalks();
        });
    });

    // Reset Filters Listener
    resetFiltersBtn.addEventListener('click', () => {
        searchInput.value = '';
        searchQuery = '';
        clearSearchBtn.style.display = 'none';
        
        categoryChips.forEach(c => c.classList.remove('active'));
        document.getElementById('chip-all').classList.add('active');
        activeCategory = 'all';
        
        filterTalks();
    });

    // Core Filter Logic
    function filterTalks() {
        let visibleTalksCount = 0;
        const totalTalks = document.querySelectorAll('.timeline-item.type-talk').length;
        const isFiltering = (activeCategory !== 'all' || searchQuery !== '');

        timelineItems.forEach(item => {
            if (item.classList.contains('type-talk')) {
                // Read filter properties
                const title = item.getAttribute('data-title') || '';
                const description = item.getAttribute('data-description') || '';
                const categories = item.getAttribute('data-categories') || '';
                const speakers = item.getAttribute('data-speakers') || '';

                // Matching conditions
                const matchesCategory = (activeCategory === 'all' || categories.includes(activeCategory.toLowerCase()));
                const matchesSearch = (searchQuery === '' || 
                                       title.includes(searchQuery) || 
                                       description.includes(searchQuery) || 
                                       speakers.includes(searchQuery) ||
                                       categories.includes(searchQuery));

                if (matchesCategory && matchesSearch) {
                    item.classList.remove('filtered-out');
                    visibleTalksCount++;
                } else {
                    item.classList.add('filtered-out');
                }
            } else if (item.classList.contains('type-break')) {
                // If the user is actively searching or filtering by track, hide breaks to avoid clutter.
                // Otherwise, show them so the schedule timeline is fully readable.
                if (isFiltering) {
                    item.classList.add('filtered-out');
                } else {
                    item.classList.remove('filtered-out');
                }
            }
        });

        // Update Results Metadata
        if (isFiltering) {
            visibleCountEl.innerHTML = `${visibleTalksCount} of ${totalTalks} matching`;
        } else {
            visibleCountEl.innerHTML = `${totalTalks} total`;
        }

        // Handle No Results State
        if (visibleTalksCount === 0 && isFiltering) {
            noResultsPanel.style.display = 'flex';
            if (timelineLine) timelineLine.style.display = 'none';
        } else {
            noResultsPanel.style.display = 'none';
            if (timelineLine) timelineLine.style.display = 'block';
        }
    }

    // Countdown Timer Logic
    function initCountdown() {
        const countdownContainer = document.getElementById('countdown-wrapper');
        if (!countdownContainer) return;

        const targetDateStr = countdownContainer.getAttribute('data-date');
        const targetDate = new Date(targetDateStr).getTime();

        const daysEl = document.getElementById('days');
        const hoursEl = document.getElementById('hours');
        const minutesEl = document.getElementById('minutes');
        const secondsEl = document.getElementById('seconds');

        function updateTimer() {
            const now = new Date().getTime();
            const distance = targetDate - now;

            if (distance < 0) {
                // Event is in progress or completed
                document.querySelector('.countdown-title').textContent = 'Summit Status';
                countdownContainer.querySelector('.countdown-timer').innerHTML = `
                    <div style="font-family: var(--font-heading); font-size: 1.25rem; font-weight: 600; color: var(--gcp-green);">
                        <i class="fa-solid fa-circle-check"></i> Event in Progress / Archives Live
                    </div>
                `;
                clearInterval(timerInterval);
                return;
            }

            // Calculations
            const days = Math.floor(distance / (1000 * 60 * 60 * 24));
            const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
            const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
            const seconds = Math.floor((distance % (1000 * 60)) / 1000);

            // Output values, zero padded
            daysEl.textContent = String(days).padStart(2, '0');
            hoursEl.textContent = String(hours).padStart(2, '0');
            minutesEl.textContent = String(minutes).padStart(2, '0');
            secondsEl.textContent = String(seconds).padStart(2, '0');
        }

        updateTimer(); // Initial call
        const timerInterval = setInterval(updateTimer, 1000);
    }
});
