mutation_body = document.getElementsByTagName('body')[0];
mutation_config = { childList: true, subtree: true }; // Need to get all DOM changes in the body

recordedMutations = Array()

const callback = function(mutationsList, observer) {
    for(const mutation of mutationsList) {
        if (mutation.type === 'childList') {
        	for(let node of mutation.addedNodes){
	        	// if(!(node instanceof HTMLElement)) continue;
	        	tag = node.tagName.toLowerCase();
	        	if(tag != "form" && tag != "a" && tag != "iframe" && tag != "frame") continue; // Only keep DOM changes we are interested in
                recordedMutations.push({"xpath" : "/"+get_dompath(node), "str" : node.outerHTML}) // Need both the element handle to directly interact with the element and also its XPath so we can re-fetch it if needed
        	}
        }
    }
};

const observer = new MutationObserver(callback);
observer.observe(mutation_body, mutation_config);
console.log("Mutation observer is setup!")