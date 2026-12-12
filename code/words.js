import { createElement } from "react"

// Use the same JSX factory for server rendering and browser updates. Wrap
// visible text only, leaving component props, form values and code intact.
const prose = new Set(["p", "li", "small", "button", "a", "b", "strong", "span",
    "figcaption", "h1", "h2", "h3", "h4", "h5", "label", "summary", "dt", "dd"])

function keepWords(text) {
    if (typeof text !== "string" || !/\w[-–]\w/.test(text)) return text
    return text.split(/(\w+(?:[-–]\w+)+)/g).map((part, i) =>
        i % 2 ? createElement("span", { className: "nw", key: i }, part) : part
    )
}

export function siteElement(type, props, ...children) {
    return createElement(type, props, ...(prose.has(type) ? children.map(keepWords) : children))
}
