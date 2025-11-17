FROM node:20-alpine

WORKDIR /app

# Install dependencies
COPY package*.json ./
RUN npm install

# Copy application code
COPY . .

# Expose port
EXPOSE 5173

# Set environment variable
ENV VITE_HOST=0.0.0.0

# Run development server with host binding
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
