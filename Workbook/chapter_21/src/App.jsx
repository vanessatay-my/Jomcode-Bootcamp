// Worked example 1: shared React import
import React from 'react'

// Worked example 1: A first component
function Header() {
    return <header><h1>Postlight</h1><p>Community stories</p></header>;
}

// Worked example 2: Props describe a post
function PostCard({ post }) {
    return <article>
        <h2>{post.title}</h2>
        <p>{post.body}</p>
    </article>;
}

// Worked example 3: Lists and stable keys
function PostList({ posts }) {
    return <section>{posts.map(post =>
        <PostCard key={post.id} post={post} />
    )}</section>;
}

// Worked example 4: Conditional output and composition
const demoPosts = [{ id: 'p1', title: 'Hello', body: 'First post' },
                   { id: 'p2', title: 'Launch', body: 'We shipped it' }];
export default function App() {
    return <main><Header />
        {demoPosts.length ? <PostList posts={demoPosts} /> : <p>No posts yet</p>}
        <Footer />
    </main>;
}

// Exercise 1
function Footer() {
    return <footer><p>Jomcode Bootcamp - <a href="https://www.jomhack.com">Visit our website</a></p></footer>;
}

// Exercise 2
function PostImage({ url, title }) {
    if (!url) return null;
    return <img src={url} alt={`image for ${title}`} />;
}
