// ============================================
// HU. Fajar Cirebon - Main JavaScript
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    // Initialize sidebar toggle
    initSidebar();
    
    // Set current date
    setCurrentDate();
    
    // Initialize tooltips
    initTooltips();
    
    // Initialize photo preview
    initPhotoPreview();
    
    // Initialize delete confirmations
    initDeleteConfirm();
    
    // Initialize search functionality
    initTableSearch();
    
    // Auto-dismiss alerts
    autoDismissAlerts();
});

// ============================================
// SIDEBAR TOGGLE
// ============================================
function initSidebar() {
    const sidebar = document.getElementById('sidebar');
    const mainContent = document.getElementById('main-content');
    const toggleBtn = document.getElementById('sidebarToggle');
    
    if (!sidebar || !toggleBtn) return;
    
    // Check saved state
    const isCollapsed = localStorage.getItem('sidebarCollapsed') === 'true';
    if (isCollapsed) {
        sidebar.classList.add('collapsed');
        mainContent.classList.add('expanded');
    }
    
    toggleBtn.addEventListener('click', function() {
        sidebar.classList.toggle('collapsed');
        mainContent.classList.toggle('expanded');
        
        // Save state
        localStorage.setItem('sidebarCollapsed', sidebar.classList.contains('collapsed'));
    });
    
    // Mobile overlay
    document.addEventListener('click', function(e) {
        if (window.innerWidth <= 768) {
            if (!sidebar.contains(e.target) && !toggleBtn.contains(e.target)) {
                sidebar.classList.remove('mobile-open');
            }
        }
    });
    
    if (window.innerWidth <= 768) {
        toggleBtn.addEventListener('click', function() {
            sidebar.classList.toggle('mobile-open');
        });
    }
}

// ============================================
// CURRENT DATE
// ============================================
function setCurrentDate() {
    const dateEl = document.getElementById('currentDate');
    if (!dateEl) return;
    
    const now = new Date();
    const options = { 
        weekday: 'long', 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
    };
    dateEl.textContent = now.toLocaleDateString('id-ID', options);
}

// ============================================
// TOOLTIPS
// ============================================
function initTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// ============================================
// PHOTO PREVIEW
// ============================================
function initPhotoPreview() {
    const photoInputs = document.querySelectorAll('input[type="file"][accept*="image"]');
    photoInputs.forEach(function(input) {
        input.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (!file) return;
            
            const previewId = input.dataset.preview;
            if (!previewId) return;
            
            const preview = document.getElementById(previewId);
            if (!preview) return;
            
            const reader = new FileReader();
            reader.onload = function(e) {
                if (preview.tagName === 'IMG') {
                    preview.src = e.target.result;
                    preview.style.display = 'block';
                    const placeholder = preview.previousElementSibling;
                    if (placeholder && placeholder.classList.contains('photo-placeholder')) {
                        placeholder.style.display = 'none';
                    }
                }
            };
            reader.readAsDataURL(file);
        });
    });
}

// ============================================
// DELETE CONFIRMATION
// ============================================
function initDeleteConfirm() {
    document.querySelectorAll('.btn-delete').forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const name = btn.dataset.name || 'item ini';
            if (confirm(`Apakah Anda yakin ingin menghapus ${name}?`)) {
                btn.closest('form').submit();
            }
        });
    });
}

// ============================================
// TABLE SEARCH
// ============================================
function initTableSearch() {
    const searchInputs = document.querySelectorAll('.table-search');
    searchInputs.forEach(function(input) {
        input.addEventListener('keyup', function() {
            const tableId = input.dataset.table;
            const table = document.getElementById(tableId);
            if (!table) return;
            
            const filter = input.value.toLowerCase();
            const rows = table.querySelectorAll('tbody tr');
            
            rows.forEach(function(row) {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(filter) ? '' : 'none';
            });
        });
    });
}

// ============================================
// AUTO DISMISS ALERTS
// ============================================
function autoDismissAlerts() {
    const alerts = document.querySelectorAll('.alert-auto-dismiss');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 4000);
    });
}

// ============================================
// FORMAT CURRENCY
// ============================================
function formatCurrency(amount) {
    return new Intl.NumberFormat('id-ID', {
        style: 'currency',
        currency: 'IDR',
        minimumFractionDigits: 0
    }).format(amount);
}

// ============================================
// FORMAT NUMBER
// ============================================
function formatNumber(num) {
    return new Intl.NumberFormat('id-ID').format(num);
}

// ============================================
// KODE AUTO-FILL HONOR & POINT
// ============================================
function initKodeAutoFill() {
    const kodeSelect = document.getElementById('kode_id');
    if (!kodeSelect) return;
    
    kodeSelect.addEventListener('change', function() {
        const selectedOption = this.options[this.selectedIndex];
        const honor = selectedOption.dataset.honor;
        const point = selectedOption.dataset.point;
        
        const honorField = document.getElementById('honor_display');
        const pointField = document.getElementById('point_display');
        
        if (honorField && honor) {
            honorField.textContent = formatCurrency(honor);
        }
        if (pointField && point) {
            pointField.textContent = point;
        }
    });
}

// Initialize kode auto-fill if on berita page
if (document.getElementById('kode_id')) {
    initKodeAutoFill();
}

// ============================================
// PRINT FUNCTION
// ============================================
function printPage() {
    window.print();
}

// ============================================
// MODAL EDIT HELPERS
// ============================================
function openEditModal(modalId, data) {
    const modal = document.getElementById(modalId);
    if (!modal) return;
    
    // Fill form fields
    Object.keys(data).forEach(function(key) {
        const field = modal.querySelector(`[name="${key}"]`);
        if (field) {
            field.value = data[key];
        }
    });
    
    const bsModal = new bootstrap.Modal(modal);
    bsModal.show();
}

// ============================================
// MASA KERJA CALCULATOR
// ============================================
function calculateMasaKerja(tanggalMasuk) {
    if (!tanggalMasuk) return '-';
    
    const masuk = new Date(tanggalMasuk);
    const now = new Date();
    
    let years = now.getFullYear() - masuk.getFullYear();
    let months = now.getMonth() - masuk.getMonth();
    
    if (months < 0) {
        years--;
        months += 12;
    }
    
    if (years > 0) {
        return `${years} Tahun ${months} Bulan`;
    } else {
        return `${months} Bulan`;
    }
}

// Update masa kerja displays
document.querySelectorAll('.masa-kerja-display').forEach(function(el) {
    const tanggal = el.dataset.tanggal;
    el.textContent = calculateMasaKerja(tanggal);
});
