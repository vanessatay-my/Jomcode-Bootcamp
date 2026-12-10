// Worked example 1: shared React imports
import React, { useState, useEffect } from 'react';

// Worked example 1: State and events
function Counter() {
    const [count, setCount] = useState(0);
    return <button onClick={() => setCount(value => value + 1)}>
        Practice clicks: {count}
    </button>;
}

// Worked example 2: Controlled editor form
function Editor({ onSave }) {
  const [title, setTitle] = useState('');
  function submit(event) {
    event.preventDefault();
    if (!title.trim()) return;
    onSave(title.trim());
    setTitle('');
  }
  return <form onSubmit={submit}>
    <label>Title <input value={title} onChange={e => setTitle(e.target.value)} /></label>
    <button disabled={!title.trim()}>Add practice post</button>
  </form>;
}

// Worked example 3: Effect with cleanup
function useDocumentTitle(title) {
  useEffect(() => {
    const previous = document.title;
    document.title = title;
    return () => { document.title = previous; };
  }, [title]);
}

// Worked example 4: Data-fetching custom hook
function usePosts(url) {
  const [state, setState] = useState({ posts: [], loading: true, error: '' });
  useEffect(() => {
    const controller = new AbortController();
    setState({ posts: [], loading: true, error: '' });
    fetch(url, { signal: controller.signal }).then(response => {
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return response.json();
    }).then(posts => setState({ posts, loading: false, error: '' }))
      .catch(error => { if (error.name !== 'AbortError')
        setState({ posts: [], loading: false, error: error.message }); });
        return () => controller.abort();
  }, [url]);
  return state;
}


function App() {
    const [posts, setPosts] = useState([]);

    function savePost(title) {
        setPosts(currentPosts => [...currentPosts, title]);
    }

    return (
        <div>
            <h1>Chapter 22 Practice</h1>

            <Counter />

            <Editor onSave={savePost} />

            <h2>My Practice Posts</h2>

            {posts.map((post, index) => (
                <p key={index}>{post}</p>
            ))}
        </div>
    );
}

export default App;



