<template>
  <div>
    <h1>留言板</h1>

    <PostEditor
      v-if="auth.role !== 'visitor'"
      @submit="create"
    />

    <PostList
      :posts="board.posts"
      :isAdmin="auth.role === 'admin'"
      @delete="remove"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted } from "vue";
import { useBoardStore } from "../stores/board";
import { useAuthStore } from "../stores/auth";
import PostEditor from "../components/PostEditor.vue";
import PostList from "../components/PostList.vue";

const board = useBoardStore();
const auth = useAuthStore();

onMounted(board.load);

const create = (content: string) => board.create(content);
const remove = (id: string) => board.remove(id);
</script>