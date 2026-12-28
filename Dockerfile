# The marketing site on the OVH server: the repo's files served by Caddy with the rules in Caddyfile, and the blog's own
# timer (deploy/serve.sh). Built and published by .github/workflows/build-images.yml on every push to main (README,
# Hosting).

# The blog: posts that are already due go into the site, and the next 30 days are packed for the server to put up itself.
# The full Node image, because it comes with the Python that the fact check needs.
FROM public.ecr.aws/docker/library/node:22-bookworm AS blog
WORKDIR /site
COPY . .
RUN node tools/blog-publish.mjs --catch-up && cp -a /site /live && mkdir /releases && node tools/blog-publish.mjs --releases /releases
# The commit this image is built from, at tryomniscient.com/version.json, so a deploy can check it went live.
ARG GIT_COMMIT=""
# Files the site never serves stay out of the image (Caddyfile refuses them too).
RUN cd /live && rm -rf .claude docs tools partials blog/_src deploy Dockerfile README.md CLAUDE.md .mcp.json .htaccess \
  && find . -name '*.shot.html' -delete && printf '{"commit":"%s"}\n' "$GIT_COMMIT" > version.json

FROM public.ecr.aws/docker/library/caddy:2.10-alpine
COPY Caddyfile /etc/caddy/Caddyfile
COPY --chmod=755 deploy/serve.sh /usr/local/bin/serve-site
COPY --from=blog /live /srv
COPY --from=blog /releases /releases
EXPOSE 8080
CMD ["serve-site"]
