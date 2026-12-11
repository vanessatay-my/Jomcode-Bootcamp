// Exercise 2
import { useState, useRef } from 'react';

export function useRequest() {
    // Track whether a request is running
    const [busy, setBusy] = useState(false);

    // Store error and success messages
    const [error, setError] = useState('');
    const [message, setMessage] = useState('');

    // Prevent duplicate requests immediately
    const inFlight = useRef(false);

    async function run(action, successMessage = '') {

        // Stop if another request is already running
        if (inFlight.current) return false;

        // Lock the request
        inFlight.current = true;
        setBusy(true);

        // Clear previous feedback
        setError('');
        setMessage('');

        try {
            // Execute the requested operation
            const result = await action();

            // Show success feedback
            if (result !== false && successMessage) {
                setMessage(successMessage);
            }

            return result;

        } catch (failure) {
            // Display the error
            setError(failure.message || 'Something went wrong.');

            return false;

        } finally {
            // Always release the lock
            inFlight.current = false;
            setBusy(false);
        }
    }

    return { busy, error, message, run };
}
