/**
 * Google Places Autocomplete - auto-initialize on inputs with data-google-places="true"
 */
(function() {
    'use strict';

    function initializeAutocomplete() {
        if (typeof google === 'undefined' || !google.maps || !google.maps.places) {
            return;
        }

        var addressInputs = document.querySelectorAll('input[data-google-places="true"]');
        var i, input;

        for (i = 0; i < addressInputs.length; i++) {
            input = addressInputs[i];
            if (input.dataset.initialized === 'true') {
                return;
            }

            var countryRestriction = input.dataset.countryRestriction || input.getAttribute('data-country-restriction') || 'ca';
            var options = {
                types: ['address']
            };
            if (countryRestriction) {
                options.componentRestrictions = { country: countryRestriction };
            }

            var autocomplete = new google.maps.places.Autocomplete(input, options);

            autocomplete.addListener('place_changed', function() {
                var place = autocomplete.getPlace();
                if (place && place.formatted_address) {
                    input.value = place.formatted_address;
                    try {
                        input.dispatchEvent(new Event('change', { bubbles: true }));
                    } catch (e) {
                        var ev = document.createEvent('HTMLEvents');
                        ev.initEvent('change', true, true);
                        input.dispatchEvent(ev);
                    }
                }
            });

            input.dataset.initialized = 'true';
        }
    }

    function runWhenReady() {
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', function onReady() {
                document.removeEventListener('DOMContentLoaded', onReady);
                if (typeof google !== 'undefined' && google.maps && google.maps.places) {
                    initializeAutocomplete();
                } else {
                    window.addEventListener('load', initializeAutocomplete);
                }
            });
        } else {
            if (typeof google !== 'undefined' && google.maps && google.maps.places) {
                initializeAutocomplete();
            } else {
                window.addEventListener('load', initializeAutocomplete);
            }
        }
    }

    runWhenReady();
})();
