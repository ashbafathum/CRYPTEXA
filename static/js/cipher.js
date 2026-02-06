/**
 * CRYPTEXA Cipher Handling Script
 * Unified handler for all cipher forms
 */

document.addEventListener('DOMContentLoaded', () => {
    const cipherForm = document.querySelector('form');

    if (cipherForm) {
        cipherForm.addEventListener('submit', async function (e) {
            e.preventDefault();

            const submitBtn = this.querySelector('button[type="submit"]');
            const errorContainer = document.getElementById('errorContainer');
            const resultsSection = document.getElementById('resultsSection');

            // Get mode (encrypt/decrypt) if toggle exists, default to encrypt
            const mode = document.querySelector('input[name="mode"]:checked')?.value || 'encrypt';

            // Collect Form Data
            const formData = new FormData(this);
            const payload = Object.fromEntries(formData.entries());
            payload.mode = mode; // Ensure mode is set

            // Handle numeric inputs (shift, rails)
            if (payload.shift) payload.shift = parseInt(payload.shift);
            if (payload.key && !isNaN(payload.key) && payload.key !== '') payload.key = parseInt(payload.key); // For rail fence if named key

            // Key mapping for consistency
            // Some forms might use 'shift', 'rails', or 'key'. Make sure backend receives what it expects.
            // Caesar sends 'shift', Railfence 'rails' (mapped to key for generic handler?), others 'key'.
            // The unified backend helper expects 'key' generically for second arg, OR specific naming.
            // Let's adjust payload to match backend/routes logic if needed. 
            // The python `process_cipher_request` uses `data.get('key')`. 
            // BUT Caesar logic uses `shift`. Rail Fence uses `rails`.
            // Let's just pass everything and let Python sort it out? 
            // NO, Python `process_cipher_request` passes `key` arg to the cipher function.
            // So we MUST normalize the input parameter name to `key` for the backend wrapper, 
            // UNLESS the specific cipher function expects `shift` or `rails` as named arguments.
            // Wait, Python's `func(plaintext, key)` call implies positional arguments.
            // So as long as we pass the correct value as the second argument, it's fine.
            // BUT `process_cipher_request` grabs `data.get('key')`.
            // So for Caesar, we should send `key` containing the shift.
            // For Rail Fence, `key` containing the rails.

            if (payload.shift !== undefined) payload.key = payload.shift;
            if (payload.rails !== undefined) payload.key = payload.rails;

            // UI Updates
            errorContainer.innerHTML = '';
            submitBtn.disabled = true;
            submitBtn.textContent = 'Processing...';

            try {
                // Determine endpoint from current URL path
                const endpoint = window.location.pathname;

                const response = await fetch(endpoint, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });

                const data = await response.json();

                if (!response.ok) throw new Error(data.error || 'Operation failed');

                // Display Result
                document.getElementById('resultDisplay').textContent = data.result;

                resultsSection.classList.add('active');
                resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

            } catch (error) {
                errorContainer.innerHTML = `
                    <div class="error-message">
                        <strong>Error:</strong> ${error.message}
                    </div>
                `;
            } finally {
                submitBtn.disabled = false;
                submitBtn.textContent = mode === 'encrypt' ? 'Encrypt' : 'Decrypt';
            }
        });
    }
});
