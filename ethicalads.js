(() => {
  if (window.__ryokuDocsAds) return
  window.__ryokuDocsAds = true

  const sponsor = document.createElement('aside')
  sponsor.id = 'ryoku-docs-sponsor'
  sponsor.setAttribute('aria-label', 'Advertisement')

  const slot = document.createElement('div')
  slot.id = 'docs-inline'
  slot.className = 'flat adaptive-css'
  slot.setAttribute('data-ea-publisher', 'ryokudev')
  slot.setAttribute('data-ea-type', 'text')
  sponsor.appendChild(slot)

  let started = false
  const mount = () => {
    const content = document.getElementById('content-area')
    if (!content) return
    if (sponsor.parentElement !== content) content.prepend(sponsor)
    if (started) return
    started = true

    const script = document.createElement('script')
    script.async = true
    script.src = 'https://media.ethicalads.io/media/client/ethicalads.min.js'
    script.addEventListener('load', () => {
      void window.ethicalads.wait.then(placements => {
        for (const placement of placements) {
          placement.canRotate = () => false
          const inViewport = placement.inViewport.bind(placement)
          placement.inViewport = element =>
            element.isConnected && element.getClientRects().length > 0 && inViewport(element)
        }
      })
    }, { once: true })
    document.head.appendChild(script)
  }

  mount()
  window.addEventListener('mintlify:navigate', mount)
})()
