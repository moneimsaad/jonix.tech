// Files in public/, addressed under the path the site is served from (/ or /<repo>/)
export const asset = (path: string) => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${path}`;
